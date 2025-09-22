from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q, Count, Avg, Sum
from django.utils import timezone
from datetime import datetime, timedelta
from django.contrib.auth import get_user_model
from .models import (
    DashboardMetric, UserProductivityReport, TeamPerformanceReport,
    BehavioralInsight, Notification, SystemAlert
)
from .serializers import (
    DashboardMetricSerializer, UserProductivityReportSerializer,
    TeamPerformanceReportSerializer, BehavioralInsightSerializer,
    NotificationSerializer, SystemAlertSerializer
)

User = get_user_model()


class DashboardMetricListView(generics.ListAPIView):
    """List dashboard metrics"""
    
    serializer_class = DashboardMetricSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return DashboardMetric.objects.all().order_by('-calculated_at')


class UserProductivityReportListView(generics.ListAPIView):
    """List user productivity reports"""
    
    serializer_class = UserProductivityReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return UserProductivityReport.objects.filter(user=self.request.user)


class TeamPerformanceReportListView(generics.ListAPIView):
    """List team performance reports"""
    
    serializer_class = TeamPerformanceReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Users can only see reports for teams they belong to
        from users.models import Team
        user_teams = Team.objects.filter(
            Q(members=self.request.user) | Q(scrum_master=self.request.user)
        )
        return TeamPerformanceReport.objects.filter(team__in=user_teams)


class BehavioralInsightListView(generics.ListAPIView):
    """List behavioral insights"""
    
    serializer_class = BehavioralInsightSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return BehavioralInsight.objects.filter(
            Q(user=self.request.user) | Q(team__members=self.request.user)
        )


class NotificationListView(generics.ListAPIView):
    """List user notifications"""
    
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class NotificationDetailView(generics.RetrieveUpdateAPIView):
    """Retrieve and update notification"""
    
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class SystemAlertListView(generics.ListAPIView):
    """List system alerts"""
    
    serializer_class = SystemAlertSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return SystemAlert.objects.filter(
            Q(affected_users=self.request.user) | Q(affected_teams__members=self.request.user)
        ).distinct()


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def analytics_dashboard(request):
    """Get analytics dashboard data"""
    user = request.user
    
    # Get basic metrics
    from tasks.models import Task, Project
    from users.models import Team
    
    # User's task metrics
    user_tasks = Task.objects.filter(
        Q(assigned_to=user) | Q(created_by=user)
    )
    
    total_tasks = user_tasks.count()
    completed_tasks = user_tasks.filter(status='done').count()
    overdue_tasks = user_tasks.filter(
        due_date__lt=timezone.now(),
        status__in=['todo', 'in_progress', 'review']
    ).count()
    
    # Team metrics (if user is in teams)
    user_teams = Team.objects.filter(
        Q(members=user) | Q(scrum_master=user)
    )
    
    team_tasks = Task.objects.filter(
        project__team__in=user_teams
    )
    
    team_total_tasks = team_tasks.count()
    team_completed_tasks = team_tasks.filter(status='done').count()
    
    # Recent insights
    recent_insights = BehavioralInsight.objects.filter(
        Q(user=user) | Q(team__in=user_teams)
    )[:5]
    
    # Unread notifications
    unread_notifications = Notification.objects.filter(
        user=user, is_read=False
    ).count()
    
    return Response({
        'user_metrics': {
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'overdue_tasks': overdue_tasks,
            'completion_rate': round((completed_tasks / total_tasks * 100) if total_tasks > 0 else 0, 2)
        },
        'team_metrics': {
            'total_tasks': team_total_tasks,
            'completed_tasks': team_completed_tasks,
            'completion_rate': round((team_completed_tasks / team_total_tasks * 100) if team_total_tasks > 0 else 0, 2)
        },
        'recent_insights': BehavioralInsightSerializer(recent_insights, many=True).data,
        'unread_notifications': unread_notifications
    })


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def generate_productivity_report(request):
    """Generate productivity report for user"""
    user = request.user
    
    # Get date range from request
    start_date = request.data.get('start_date')
    end_date = request.data.get('end_date')
    
    if not start_date or not end_date:
        return Response(
            {'error': 'start_date and end_date are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
    except ValueError:
        return Response(
            {'error': 'Invalid date format. Use YYYY-MM-DD'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Check if report already exists
    existing_report = UserProductivityReport.objects.filter(
        user=user, period_start=start_date, period_end=end_date
    ).first()
    
    if existing_report:
        return Response({
            'message': 'Report already exists',
            'report': UserProductivityReportSerializer(existing_report).data
        })
    
    # Generate report data
    from tasks.models import Task, TimeLog
    
    user_tasks = Task.objects.filter(
        Q(assigned_to=user) | Q(created_by=user),
        created_at__date__range=[start_date, end_date]
    )
    
    tasks_created = user_tasks.filter(created_by=user).count()
    tasks_completed = user_tasks.filter(status='done').count()
    tasks_overdue = user_tasks.filter(
        due_date__lt=timezone.now(),
        status__in=['todo', 'in_progress', 'review']
    ).count()
    
    time_logs = TimeLog.objects.filter(
        user=user,
        date__range=[start_date, end_date]
    )
    total_hours_logged = time_logs.aggregate(total=Sum('hours'))['total'] or 0
    
    # Calculate average completion time
    completed_tasks_with_time = user_tasks.filter(
        status='done',
        created_at__isnull=False
    )
    
    avg_completion_time = 0
    if completed_tasks_with_time.exists():
        completion_times = []
        for task in completed_tasks_with_time:
            if task.updated_at and task.created_at:
                completion_time = (task.updated_at - task.created_at).total_seconds() / 3600  # hours
                completion_times.append(completion_time)
        
        if completion_times:
            avg_completion_time = sum(completion_times) / len(completion_times)
    
    # Calculate productivity score (simple formula)
    productivity_score = 0
    if tasks_created > 0:
        productivity_score = (tasks_completed / tasks_created) * 100
        if tasks_overdue > 0:
            productivity_score -= (tasks_overdue / tasks_created) * 20
    
    # Create report
    report = UserProductivityReport.objects.create(
        user=user,
        period_start=start_date,
        period_end=end_date,
        tasks_created=tasks_created,
        tasks_completed=tasks_completed,
        tasks_overdue=tasks_overdue,
        total_hours_logged=total_hours_logged,
        avg_task_completion_time=avg_completion_time,
        productivity_score=max(0, productivity_score)
    )
    
    return Response({
        'message': 'Productivity report generated successfully',
        'report': UserProductivityReportSerializer(report).data
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_notification_read(request, notification_id):
    """Mark a notification as read"""
    try:
        notification = Notification.objects.get(
            id=notification_id,
            user=request.user
        )
        notification.is_read = True
        notification.save()
        
        return Response({'message': 'Notification marked as read'})
    except Notification.DoesNotExist:
        return Response(
            {'error': 'Notification not found'},
            status=status.HTTP_404_NOT_FOUND
        )