from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import Project, Task, TaskComment, TaskAttachment, TaskActivity, TimeLog


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Enhanced Project admin with better display"""
    
    list_display = ('name', 'created_by', 'team', 'task_count', 'progress_bar', 'is_active', 'created_at', 'project_actions')
    list_filter = ('is_active', 'created_at', 'team')
    search_fields = ('name', 'description', 'created_by__username', 'team__name')
    ordering = ('-created_at',)
    list_per_page = 25
    
    def progress_bar(self, obj):
        """Display progress as a visual bar"""
        progress = obj.progress_percentage or 0
        color = 'green' if progress >= 80 else 'orange' if progress >= 50 else 'red'
        return format_html(
            '<div style="width: 100px; background-color: #f0f0f0; border-radius: 10px; overflow: hidden;">'
            '<div style="width: {}%; background-color: {}; height: 20px; text-align: center; color: white; line-height: 20px; font-size: 12px;">'
            '{}%</div></div>',
            progress, color, progress
        )
    progress_bar.short_description = 'Progress'
    
    def project_actions(self, obj):
        """Add custom action buttons"""
        return format_html(
            '<a class="button" href="{}" target="_blank">View Tasks</a>',
            f'/admin/tasks/task/?project__id__exact={obj.id}'
        )
    project_actions.short_description = 'Actions'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Enhanced Task admin with better display and functionality"""
    
    list_display = ('title', 'project', 'assigned_to', 'status_badge', 'priority_badge', 'due_date', 'is_overdue', 'created_at', 'task_actions')
    list_filter = ('status', 'priority', 'category', 'is_archived', 'created_at', 'project', 'assigned_to')
    search_fields = ('title', 'description', 'assigned_to__username', 'created_by__username', 'project__name')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    list_per_page = 25
    
    def status_badge(self, obj):
        """Display status as a colored badge"""
        colors = {
            'todo': '#6c757d',
            'in_progress': '#007bff',
            'review': '#ffc107',
            'done': '#28a745',
            'cancelled': '#dc3545'
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; text-transform: uppercase;">{}</span>',
            color, obj.status.replace('_', ' ')
        )
    status_badge.short_description = 'Status'
    
    def priority_badge(self, obj):
        """Display priority as a colored badge"""
        colors = {
            'low': '#28a745',
            'medium': '#ffc107',
            'high': '#fd7e14',
            'urgent': '#dc3545'
        }
        color = colors.get(obj.priority, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 4px 8px; border-radius: 4px; font-size: 12px; text-transform: uppercase;">{}</span>',
            color, obj.priority
        )
    priority_badge.short_description = 'Priority'
    
    def task_actions(self, obj):
        """Add custom action buttons"""
        return format_html(
            '<a class="button" href="{}" target="_blank">View Details</a>',
            f'/admin/tasks/task/{obj.id}/change/'
        )
    task_actions.short_description = 'Actions'


@admin.register(TaskComment)
class TaskCommentAdmin(admin.ModelAdmin):
    """Task Comment admin"""
    
    list_display = ('task', 'author', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('content', 'author__username', 'task__title')
    ordering = ('-created_at',)


@admin.register(TaskAttachment)
class TaskAttachmentAdmin(admin.ModelAdmin):
    """Task Attachment admin"""
    
    list_display = ('filename', 'task', 'uploaded_by', 'file_size', 'uploaded_at')
    list_filter = ('uploaded_at',)
    search_fields = ('filename', 'task__title', 'uploaded_by__username')
    ordering = ('-uploaded_at',)


@admin.register(TaskActivity)
class TaskActivityAdmin(admin.ModelAdmin):
    """Task Activity admin"""
    
    list_display = ('task', 'user', 'action', 'timestamp')
    list_filter = ('action', 'timestamp')
    search_fields = ('task__title', 'user__username', 'description')
    readonly_fields = ('timestamp',)
    ordering = ('-timestamp',)


@admin.register(TimeLog)
class TimeLogAdmin(admin.ModelAdmin):
    """Time Log admin"""
    
    list_display = ('task', 'user', 'hours', 'date', 'created_at')
    list_filter = ('date', 'created_at')
    search_fields = ('task__title', 'user__username', 'description')
    ordering = ('-date', '-created_at')