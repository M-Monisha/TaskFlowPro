from rest_framework import generics, status, permissions, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.db.models import Q, Count, Avg, Sum
from django.utils import timezone
from django.contrib.auth import get_user_model
from datetime import datetime, timedelta
from .models import Project, Task, TaskComment, TaskAttachment, TaskActivity, TimeLog
from .serializers import (
    ProjectSerializer, ProjectCreateSerializer, TaskSerializer, TaskCreateSerializer,
    TaskDetailSerializer, TaskCommentSerializer, TaskAttachmentSerializer,
    TaskActivitySerializer, TimeLogSerializer
)

User = get_user_model()


class ProjectListCreateView(generics.ListCreateAPIView):
    """List and create projects"""
    
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ProjectCreateSerializer
        return ProjectSerializer
    
    def get_queryset(self):
        # Users can only see projects from their teams or projects they created
        return Project.objects.filter(
            Q(team__members=self.request.user) | 
            Q(team__scrum_master=self.request.user) |
            Q(created_by=self.request.user)
        ).distinct()


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a project"""
    
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Project.objects.filter(
            Q(team__members=self.request.user) | 
            Q(team__scrum_master=self.request.user) |
            Q(created_by=self.request.user)
        ).distinct()


class TaskListCreateView(generics.ListCreateAPIView):
    """List and create tasks"""
    
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'due_date', 'priority', 'status']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return TaskCreateSerializer
        return TaskSerializer
    
    def get_queryset(self):
        queryset = Task.objects.filter(
            Q(project__team__members=self.request.user) | 
            Q(project__team__scrum_master=self.request.user) |
            Q(project__created_by=self.request.user) |
            Q(assigned_to=self.request.user) |
            Q(created_by=self.request.user)
        ).distinct()
        
        # Filter by status
        status_filter = self.request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Filter by assigned user
        assigned_to = self.request.query_params.get('assigned_to')
        if assigned_to:
            queryset = queryset.filter(assigned_to_id=assigned_to)
        
        # Filter by project
        project_id = self.request.query_params.get('project')
        if project_id:
            queryset = queryset.filter(project_id=project_id)
        
        return queryset


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a task"""
    
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Task.objects.filter(
            Q(project__team__members=self.request.user) | 
            Q(project__team__scrum_master=self.request.user) |
            Q(project__created_by=self.request.user) |
            Q(assigned_to=self.request.user) |
            Q(created_by=self.request.user)
        ).distinct()
    
    def update(self, request, *args, **kwargs):
        task = self.get_object()
        old_status = task.status
        
        response = super().update(request, *args, **kwargs)
        
        # Log status change
        if old_status != task.status:
            TaskActivity.objects.create(
                task=task,
                user=request.user,
                action='status_changed',
                description=f'Status changed from {old_status} to {task.status}',
                old_value=old_status,
                new_value=task.status
            )
        
        return response


class TaskCommentListCreateView(generics.ListCreateAPIView):
    """List and create task comments"""
    
    serializer_class = TaskCommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        task_id = self.kwargs['task_id']
        return TaskComment.objects.filter(task_id=task_id)
    
    def perform_create(self, serializer):
        task_id = self.kwargs['task_id']
        task = Task.objects.get(id=task_id)
        serializer.save(task=task)
        
        # Log activity
        TaskActivity.objects.create(
            task=task,
            user=self.request.user,
            action='commented',
            description=f'Added comment: {serializer.validated_data["content"][:50]}...'
        )


class TaskAttachmentListCreateView(generics.ListCreateAPIView):
    """List and create task attachments"""
    
    serializer_class = TaskAttachmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        task_id = self.kwargs['task_id']
        return TaskAttachment.objects.filter(task_id=task_id)
    
    def perform_create(self, serializer):
        task_id = self.kwargs['task_id']
        task = Task.objects.get(id=task_id)
        serializer.save(task=task)
        
        # Log activity
        TaskActivity.objects.create(
            task=task,
            user=self.request.user,
            action='attachment_added',
            description=f'Added attachment: {serializer.validated_data["filename"]}'
        )


class TimeLogListCreateView(generics.ListCreateAPIView):
    """List and create time logs"""
    
    serializer_class = TimeLogSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        task_id = self.kwargs['task_id']
        return TimeLog.objects.filter(task_id=task_id)
    
    def perform_create(self, serializer):
        task_id = self.kwargs['task_id']
        task = Task.objects.get(id=task_id)
        serializer.save(task=task)
        
        # Update task actual hours
        total_hours = TimeLog.objects.filter(task=task).aggregate(
            total=Sum('hours')
        )['total'] or 0
        task.actual_hours = total_hours
        task.save()
        
        # Log activity
        TaskActivity.objects.create(
            task=task,
            user=self.request.user,
            action='time_logged',
            description=f'Logged {serializer.validated_data["hours"]} hours'
        )


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def task_dashboard(request):
    """Get task dashboard data"""
    user = request.user
    
    # Get user's tasks
    user_tasks = Task.objects.filter(
        Q(assigned_to=user) | Q(created_by=user)
    )
    
    # Get task statistics
    total_tasks = user_tasks.count()
    completed_tasks = user_tasks.filter(status='done').count()
    in_progress_tasks = user_tasks.filter(status='in_progress').count()
    overdue_tasks = user_tasks.filter(
        due_date__lt=timezone.now(),
        status__in=['todo', 'in_progress', 'review']
    ).count()
    
    # Get recent activities
    recent_activities = TaskActivity.objects.filter(
        task__in=user_tasks
    )[:10]
    
    return Response({
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'in_progress_tasks': in_progress_tasks,
        'overdue_tasks': overdue_tasks,
        'recent_activities': TaskActivitySerializer(recent_activities, many=True).data
    })


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def assign_task(request, task_id):
    """Assign a task to a user"""
    try:
        task = Task.objects.get(id=task_id)
        assigned_to_id = request.data.get('assigned_to')
        
        if assigned_to_id:
            assigned_user = User.objects.get(id=assigned_to_id)
            task.assigned_to = assigned_user
            task.save()
            
            # Log activity
            TaskActivity.objects.create(
                task=task,
                user=request.user,
                action='assigned',
                description=f'Task assigned to {assigned_user.username}'
            )
            
            return Response({'message': 'Task assigned successfully'})
        else:
            return Response({'error': 'assigned_to is required'}, status=status.HTTP_400_BAD_REQUEST)
            
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)