from django.contrib import admin
from .models import (
    DashboardMetric, UserProductivityReport, TeamPerformanceReport,
    BehavioralInsight, Notification, SystemAlert, DailySummary,
    FocusReminder, OptimalSchedule, UserActivityLog, TaskNotification
)


@admin.register(DashboardMetric)
class DashboardMetricAdmin(admin.ModelAdmin):
    """Dashboard Metric admin"""
    
    list_display = ('metric_type', 'value', 'calculated_at', 'period_start', 'period_end')
    list_filter = ('metric_type', 'calculated_at')
    search_fields = ('metric_type',)
    readonly_fields = ('calculated_at',)
    ordering = ('-calculated_at',)


@admin.register(UserProductivityReport)
class UserProductivityReportAdmin(admin.ModelAdmin):
    """User Productivity Report admin"""
    
    list_display = ('user', 'period_start', 'period_end', 'tasks_completed', 'productivity_score', 'generated_at')
    list_filter = ('period_start', 'period_end', 'generated_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('generated_at',)
    ordering = ('-generated_at',)


@admin.register(TeamPerformanceReport)
class TeamPerformanceReportAdmin(admin.ModelAdmin):
    """Team Performance Report admin"""
    
    list_display = ('team', 'period_start', 'period_end', 'completed_tasks', 'team_productivity_score', 'generated_at')
    list_filter = ('period_start', 'period_end', 'generated_at')
    search_fields = ('team__name',)
    readonly_fields = ('generated_at',)
    ordering = ('-generated_at',)


@admin.register(BehavioralInsight)
class BehavioralInsightAdmin(admin.ModelAdmin):
    """Behavioral Insight admin"""
    
    list_display = ('title', 'insight_type', 'user', 'team', 'confidence_score', 'generated_at')
    list_filter = ('insight_type', 'generated_at')
    search_fields = ('title', 'description', 'user__username', 'team__name')
    readonly_fields = ('generated_at',)
    ordering = ('-generated_at',)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Notification admin"""
    
    list_display = ('user', 'notification_type', 'title', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'message', 'user__username')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)


@admin.register(SystemAlert)
class SystemAlertAdmin(admin.ModelAdmin):
    """System Alert admin"""
    
    list_display = ('title', 'alert_type', 'severity', 'is_resolved', 'created_at')
    list_filter = ('alert_type', 'severity', 'is_resolved', 'created_at')
    search_fields = ('title', 'description')
    filter_horizontal = ('affected_users', 'affected_teams')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)


@admin.register(DailySummary)
class DailySummaryAdmin(admin.ModelAdmin):
    """Daily Summary admin"""
    
    list_display = ('user', 'date', 'summary_type', 'productivity_score', 'shared_with_team', 'created_at')
    list_filter = ('summary_type', 'shared_with_team', 'date', 'created_at')
    search_fields = ('user__username', 'user__email', 'key_achievements')
    readonly_fields = ('created_at',)
    date_hierarchy = 'date'
    ordering = ('-date', '-created_at')


@admin.register(FocusReminder)
class FocusReminderAdmin(admin.ModelAdmin):
    """Focus Reminder admin"""
    
    list_display = ('title', 'sender', 'reminder_type', 'recipients_count', 'sent_at')
    list_filter = ('reminder_type', 'sent_at')
    search_fields = ('title', 'message', 'sender__username')
    readonly_fields = ('sent_at',)
    filter_horizontal = ('recipients',)
    ordering = ('-sent_at',)
    
    def recipients_count(self, obj):
        return obj.recipients.count()
    recipients_count.short_description = 'Recipients'


@admin.register(OptimalSchedule)
class OptimalScheduleAdmin(admin.ModelAdmin):
    """Optimal Schedule admin"""
    
    list_display = ('user', 'date', 'efficiency_score', 'applied', 'created_at')
    list_filter = ('applied', 'date', 'created_at')
    search_fields = ('user__username', 'productivity_insights')
    readonly_fields = ('created_at',)
    date_hierarchy = 'date'
    ordering = ('-date', '-created_at')


@admin.register(UserActivityLog)
class UserActivityLogAdmin(admin.ModelAdmin):
    """User Activity Log admin"""
    
    list_display = ('user', 'activity_type', 'timestamp', 'session_id')
    list_filter = ('activity_type', 'timestamp', 'user')
    search_fields = ('user__username', 'details')
    readonly_fields = ('timestamp',)
    date_hierarchy = 'timestamp'
    ordering = ('-timestamp',)


@admin.register(TaskNotification)
class TaskNotificationAdmin(admin.ModelAdmin):
    """Task Notification admin"""
    
    list_display = ('title', 'user', 'task', 'notification_type', 'priority', 'is_read', 'sent_at')
    list_filter = ('notification_type', 'priority', 'is_read', 'sent_at')
    search_fields = ('title', 'message', 'user__username', 'task__title')
    readonly_fields = ('sent_at', 'read_at')
    date_hierarchy = 'sent_at'
    ordering = ('-sent_at',)