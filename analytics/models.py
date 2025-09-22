from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class DashboardMetric(models.Model):
    """Store dashboard metrics for caching and historical tracking"""
    
    METRIC_TYPES = [
        ('total_tasks', 'Total Tasks'),
        ('completed_tasks', 'Completed Tasks'),
        ('overdue_tasks', 'Overdue Tasks'),
        ('active_users', 'Active Users'),
        ('avg_completion_time', 'Average Completion Time'),
        ('productivity_score', 'Productivity Score'),
        ('team_performance', 'Team Performance'),
    ]
    
    metric_type = models.CharField(max_length=50, choices=METRIC_TYPES)
    value = models.FloatField()
    metadata = models.JSONField(default=dict, blank=True)
    calculated_at = models.DateTimeField(auto_now_add=True)
    period_start = models.DateTimeField()
    period_end = models.DateTimeField()
    
    class Meta:
        ordering = ['-calculated_at']
    
    def __str__(self):
        return f"{self.get_metric_type_display()}: {self.value}"


class UserProductivityReport(models.Model):
    """Individual user productivity reports"""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='productivity_reports')
    period_start = models.DateField()
    period_end = models.DateField()
    
    # Metrics
    tasks_created = models.PositiveIntegerField(default=0)
    tasks_completed = models.PositiveIntegerField(default=0)
    tasks_overdue = models.PositiveIntegerField(default=0)
    total_hours_logged = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    avg_task_completion_time = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    productivity_score = models.FloatField(default=0)
    
    # Behavioral insights
    most_active_hours = models.JSONField(default=list, blank=True)
    preferred_task_categories = models.JSONField(default=list, blank=True)
    collaboration_score = models.FloatField(default=0)
    
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-generated_at']
        unique_together = ['user', 'period_start', 'period_end']
    
    def __str__(self):
        return f"{self.user.username} - {self.period_start} to {self.period_end}"


class TeamPerformanceReport(models.Model):
    """Team-level performance reports"""
    
    team = models.ForeignKey('users.Team', on_delete=models.CASCADE, related_name='performance_reports')
    period_start = models.DateField()
    period_end = models.DateField()
    
    # Team metrics
    total_tasks = models.PositiveIntegerField(default=0)
    completed_tasks = models.PositiveIntegerField(default=0)
    overdue_tasks = models.PositiveIntegerField(default=0)
    team_productivity_score = models.FloatField(default=0)
    avg_task_completion_time = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    
    # Individual contributions
    member_contributions = models.JSONField(default=dict, blank=True)
    
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-generated_at']
        unique_together = ['team', 'period_start', 'period_end']
    
    def __str__(self):
        return f"{self.team.name} - {self.period_start} to {self.period_end}"


class BehavioralInsight(models.Model):
    """Store behavioral insights and patterns"""
    
    INSIGHT_TYPES = [
        ('productivity_pattern', 'Productivity Pattern'),
        ('collaboration_style', 'Collaboration Style'),
        ('time_management', 'Time Management'),
        ('task_preference', 'Task Preference'),
        ('workload_distribution', 'Workload Distribution'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='behavioral_insights', null=True, blank=True)
    team = models.ForeignKey('users.Team', on_delete=models.CASCADE, related_name='behavioral_insights', null=True, blank=True)
    insight_type = models.CharField(max_length=50, choices=INSIGHT_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    data = models.JSONField(default=dict, blank=True)
    confidence_score = models.FloatField(default=0)  # 0-1 scale
    generated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-generated_at']
    
    def __str__(self):
        target = self.user.username if self.user else self.team.name
        return f"{target} - {self.title}"


class Notification(models.Model):
    """System notifications for users"""
    
    NOTIFICATION_TYPES = [
        ('task_assigned', 'Task Assigned'),
        ('task_due_soon', 'Task Due Soon'),
        ('task_overdue', 'Task Overdue'),
        ('team_update', 'Team Update'),
        ('productivity_insight', 'Productivity Insight'),
        ('system_alert', 'System Alert'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"


class SystemAlert(models.Model):
    """System-wide alerts and recommendations"""
    
    ALERT_TYPES = [
        ('performance', 'Performance Alert'),
        ('workload', 'Workload Alert'),
        ('deadline', 'Deadline Alert'),
        ('collaboration', 'Collaboration Alert'),
        ('system', 'System Alert'),
    ]
    
    SEVERITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    severity = models.CharField(max_length=10, choices=SEVERITY_LEVELS)
    title = models.CharField(max_length=200)
    description = models.TextField()
    affected_users = models.ManyToManyField(User, related_name='system_alerts', blank=True)
    affected_teams = models.ManyToManyField('users.Team', related_name='system_alerts', blank=True)
    is_resolved = models.BooleanField(default=False)
    resolved_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_severity_display()} - {self.title}"


class DailySummary(models.Model):
    """Daily summary reports for meetings and productivity tracking"""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_summaries')
    date = models.DateField()
    summary_type = models.CharField(max_length=50, choices=[
        ('meeting', 'Meeting Summary'),
        ('productivity', 'Productivity Summary'),
        ('team_update', 'Team Update Summary'),
    ])
    
    # Summary content
    key_achievements = models.TextField()
    tasks_completed = models.PositiveIntegerField(default=0)
    hours_worked = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    focus_areas_tomorrow = models.TextField()
    team_updates = models.TextField(blank=True, null=True)
    
    # Metrics
    productivity_score = models.FloatField(default=0)
    collaboration_score = models.FloatField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    shared_with_team = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['user', 'date', 'summary_type']
    
    def __str__(self):
        return f"{self.user.username} - {self.date} ({self.get_summary_type_display()})"


class FocusReminder(models.Model):
    """Focus reminders sent to team members"""
    
    REMINDER_TYPES = [
        ('productivity', 'Productivity Reminder'),
        ('deadline', 'Deadline Reminder'),
        ('focus', 'Focus Reminder'),
        ('collaboration', 'Collaboration Reminder'),
    ]
    
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_reminders')
    recipients = models.ManyToManyField(User, related_name='received_reminders')
    reminder_type = models.CharField(max_length=20, choices=REMINDER_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    
    # Delivery status
    sent_at = models.DateTimeField(auto_now_add=True)
    delivery_status = models.JSONField(default=dict, blank=True)  # Track delivery to each recipient
    
    class Meta:
        ordering = ['-sent_at']
    
    def __str__(self):
        return f"{self.sender.username} → {self.recipients.count()} recipients - {self.title}"


class OptimalSchedule(models.Model):
    """AI-powered optimal scheduling recommendations"""
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='optimal_schedules')
    date = models.DateField()
    
    # Schedule analysis
    task_analysis = models.JSONField(default=dict, blank=True)  # Task complexity, priority, estimated hours
    recommended_schedule = models.JSONField(default=dict, blank=True)  # Time slots and task assignments
    productivity_insights = models.TextField()
    
    # Optimization metrics
    efficiency_score = models.FloatField(default=0)
    focus_time_optimization = models.FloatField(default=0)
    collaboration_optimization = models.FloatField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    applied = models.BooleanField(default=False)
    applied_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['user', 'date']
    
    def __str__(self):
        return f"{self.user.username} - {self.date} (Efficiency: {self.efficiency_score:.1f}%)"


class UserActivityLog(models.Model):
    """Detailed user activity logging for behavioral tracking"""
    
    ACTIVITY_TYPES = [
        ('task_created', 'Task Created'),
        ('task_updated', 'Task Updated'),
        ('task_status_updated', 'Task Status Updated'),
        ('task_deleted', 'Task Deleted'),
        ('comment_added', 'Comment Added'),
        ('file_uploaded', 'File Uploaded'),
        ('time_logged', 'Time Logged'),
        ('dashboard_viewed', 'Dashboard Viewed'),
        ('report_generated', 'Report Generated'),
        ('profile_updated', 'Profile Updated'),
        ('team_joined', 'Team Joined'),
        ('notification_sent', 'Notification Sent'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_logs')
    activity_type = models.CharField(max_length=30, choices=ACTIVITY_TYPES)
    details = models.JSONField(default=dict, blank=True)  # Structured data about the activity
    timestamp = models.DateTimeField(auto_now_add=True)
    
    # Additional context
    session_id = models.CharField(max_length=100, blank=True, null=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['user', 'activity_type']),
            models.Index(fields=['timestamp']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.get_activity_type_display()} at {self.timestamp}"


class TaskNotification(models.Model):
    """Task-specific notifications with status and deadline details"""
    
    NOTIFICATION_TYPES = [
        ('status_change', 'Status Change'),
        ('deadline_approaching', 'Deadline Approaching'),
        ('deadline_overdue', 'Deadline Overdue'),
        ('assignment', 'Task Assignment'),
        ('comment', 'New Comment'),
        ('attachment', 'New Attachment'),
        ('reminder', 'Task Reminder'),
    ]
    
    PRIORITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='task_notifications')
    task = models.ForeignKey('tasks.Task', on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS, default='medium')
    
    title = models.CharField(max_length=200)
    message = models.TextField()
    metadata = models.JSONField(default=dict, blank=True)  # Additional context data
    
    # Delivery and status
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(blank=True, null=True)
    sent_at = models.DateTimeField(auto_now_add=True)
    
    # Notification channels
    email_sent = models.BooleanField(default=False)
    in_app_shown = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-sent_at']
        indexes = [
            models.Index(fields=['user', 'is_read']),
            models.Index(fields=['task', 'notification_type']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.title} ({self.get_priority_display()})"