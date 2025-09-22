from django.contrib import admin
from django.contrib.admin import AdminSite
from django.utils.html import format_html
from django.urls import path, reverse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Count, Q
from datetime import datetime, timedelta
import json


class TaskFlowAdminSite(AdminSite):
    """Custom admin site for TaskFlow Pro"""
    
    site_header = "TaskFlow Pro Administration"
    site_title = "TaskFlow Pro Admin"
    index_title = "Welcome to TaskFlow Pro Administration"
    
    def get_urls(self):
        """Add custom URLs to admin site"""
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.dashboard_view), name='admin_dashboard'),
            path('analytics/', self.admin_view(self.analytics_view), name='admin_analytics'),
            path('api/stats/', self.admin_view(self.stats_api), name='admin_stats_api'),
        ]
        return custom_urls + urls
    
    @login_required
    def dashboard_view(self, request):
        """Custom dashboard view"""
        from users.models import User
        from tasks.models import Task, Project
        from analytics.models import DashboardMetric
        
        # Get statistics
        total_users = User.objects.count()
        total_tasks = Task.objects.count()
        total_projects = Project.objects.count()
        
        # Recent activity
        recent_tasks = Task.objects.select_related('assigned_to', 'project').order_by('-created_at')[:10]
        recent_users = User.objects.order_by('-date_joined')[:5]
        
        # Task status distribution
        task_status = Task.objects.values('status').annotate(count=Count('status'))
        
        # User role distribution
        user_roles = User.objects.values('role').annotate(count=Count('role'))
        
        context = {
            'title': 'TaskFlow Pro Dashboard',
            'total_users': total_users,
            'total_tasks': total_tasks,
            'total_projects': total_projects,
            'recent_tasks': recent_tasks,
            'recent_users': recent_users,
            'task_status': list(task_status),
            'user_roles': list(user_roles),
        }
        
        return render(request, 'admin/dashboard.html', context)
    
    @login_required
    def analytics_view(self, request):
        """Analytics view"""
        from users.models import User
        from tasks.models import Task, Project
        
        # Get date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        # Task creation over time
        tasks_over_time = Task.objects.filter(
            created_at__gte=start_date
        ).extra(
            select={'day': 'date(created_at)'}
        ).values('day').annotate(count=Count('id')).order_by('day')
        
        # User activity
        active_users = User.objects.filter(
            last_login__gte=start_date
        ).count()
        
        context = {
            'title': 'Analytics Dashboard',
            'tasks_over_time': list(tasks_over_time),
            'active_users': active_users,
            'start_date': start_date.strftime('%Y-%m-%d'),
            'end_date': end_date.strftime('%Y-%m-%d'),
        }
        
        return render(request, 'admin/analytics.html', context)
    
    @login_required
    def stats_api(self, request):
        """API endpoint for statistics"""
        from users.models import User
        from tasks.models import Task, Project
        
        stats = {
            'users': {
                'total': User.objects.count(),
                'active': User.objects.filter(is_active=True).count(),
                'by_role': list(User.objects.values('role').annotate(count=Count('role')))
            },
            'tasks': {
                'total': Task.objects.count(),
                'by_status': list(Task.objects.values('status').annotate(count=Count('status'))),
                'by_priority': list(Task.objects.values('priority').annotate(count=Count('priority')))
            },
            'projects': {
                'total': Project.objects.count(),
                'active': Project.objects.filter(is_active=True).count()
            }
        }
        
        return JsonResponse(stats)
    
    def index(self, request, extra_context=None):
        """Custom index page"""
        from users.models import User
        from tasks.models import Task, Project
        
        # Get quick stats
        stats = {
            'total_users': User.objects.count(),
            'total_tasks': Task.objects.count(),
            'total_projects': Project.objects.count(),
            'recent_tasks': Task.objects.select_related('assigned_to').order_by('-created_at')[:5],
            'recent_users': User.objects.order_by('-date_joined')[:5],
        }
        
        extra_context = extra_context or {}
        extra_context.update(stats)
        
        return super().index(request, extra_context)


# Create custom admin site instance
admin_site = TaskFlowAdminSite(name='taskflow_admin')

# Register models with custom admin site
from django.contrib.auth.models import Group
from users.models import User, UserActivity, Team
from tasks.models import Project, Task, TaskComment, TaskAttachment, TaskActivity, TimeLog
from analytics.models import (
    DashboardMetric, UserProductivityReport, TeamPerformanceReport,
    BehavioralInsight, Notification, SystemAlert
)

# Import admin classes
from users.admin import UserAdmin, UserActivityAdmin, TeamAdmin
from tasks.admin import ProjectAdmin, TaskAdmin, TaskCommentAdmin, TaskAttachmentAdmin, TaskActivityAdmin, TimeLogAdmin
from analytics.admin import DashboardMetricAdmin, UserProductivityReportAdmin, TeamPerformanceReportAdmin, BehavioralInsightAdmin, NotificationAdmin, SystemAlertAdmin

# Register all models with the custom admin site
admin_site.register(Group)
admin_site.register(User, UserAdmin)
admin_site.register(UserActivity, UserActivityAdmin)
admin_site.register(Team, TeamAdmin)
admin_site.register(Project, ProjectAdmin)
admin_site.register(Task, TaskAdmin)
admin_site.register(TaskComment, TaskCommentAdmin)
admin_site.register(TaskAttachment, TaskAttachmentAdmin)
admin_site.register(TaskActivity, TaskActivityAdmin)
admin_site.register(TimeLog, TimeLogAdmin)
admin_site.register(DashboardMetric, DashboardMetricAdmin)
admin_site.register(UserProductivityReport, UserProductivityReportAdmin)
admin_site.register(TeamPerformanceReport, TeamPerformanceReportAdmin)
admin_site.register(BehavioralInsight, BehavioralInsightAdmin)
admin_site.register(Notification, NotificationAdmin)
admin_site.register(SystemAlert, SystemAlertAdmin)
