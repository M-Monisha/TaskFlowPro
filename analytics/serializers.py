from rest_framework import serializers
from .models import (
    DashboardMetric, UserProductivityReport, TeamPerformanceReport,
    BehavioralInsight, Notification, SystemAlert
)


class DashboardMetricSerializer(serializers.ModelSerializer):
    """Dashboard metric serializer"""
    
    metric_type_display = serializers.CharField(source='get_metric_type_display', read_only=True)
    
    class Meta:
        model = DashboardMetric
        fields = [
            'id', 'metric_type', 'metric_type_display', 'value',
            'metadata', 'calculated_at', 'period_start', 'period_end'
        ]
        read_only_fields = ['id', 'calculated_at']


class UserProductivityReportSerializer(serializers.ModelSerializer):
    """User productivity report serializer"""
    
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = UserProductivityReport
        fields = [
            'id', 'user', 'period_start', 'period_end', 'tasks_created',
            'tasks_completed', 'tasks_overdue', 'total_hours_logged',
            'avg_task_completion_time', 'productivity_score',
            'most_active_hours', 'preferred_task_categories',
            'collaboration_score', 'generated_at'
        ]
        read_only_fields = ['id', 'generated_at']


class TeamPerformanceReportSerializer(serializers.ModelSerializer):
    """Team performance report serializer"""
    
    team = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = TeamPerformanceReport
        fields = [
            'id', 'team', 'period_start', 'period_end', 'total_tasks',
            'completed_tasks', 'overdue_tasks', 'team_productivity_score',
            'avg_task_completion_time', 'member_contributions', 'generated_at'
        ]
        read_only_fields = ['id', 'generated_at']


class BehavioralInsightSerializer(serializers.ModelSerializer):
    """Behavioral insight serializer"""
    
    user = serializers.StringRelatedField(read_only=True)
    team = serializers.StringRelatedField(read_only=True)
    insight_type_display = serializers.CharField(source='get_insight_type_display', read_only=True)
    
    class Meta:
        model = BehavioralInsight
        fields = [
            'id', 'user', 'team', 'insight_type', 'insight_type_display',
            'title', 'description', 'data', 'confidence_score', 'generated_at'
        ]
        read_only_fields = ['id', 'generated_at']


class NotificationSerializer(serializers.ModelSerializer):
    """Notification serializer"""
    
    user = serializers.StringRelatedField(read_only=True)
    notification_type_display = serializers.CharField(source='get_notification_type_display', read_only=True)
    
    class Meta:
        model = Notification
        fields = [
            'id', 'user', 'notification_type', 'notification_type_display',
            'title', 'message', 'is_read', 'metadata', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


class SystemAlertSerializer(serializers.ModelSerializer):
    """System alert serializer"""
    
    alert_type_display = serializers.CharField(source='get_alert_type_display', read_only=True)
    severity_display = serializers.CharField(source='get_severity_display', read_only=True)
    affected_users = serializers.StringRelatedField(many=True, read_only=True)
    affected_teams = serializers.StringRelatedField(many=True, read_only=True)
    
    class Meta:
        model = SystemAlert
        fields = [
            'id', 'alert_type', 'alert_type_display', 'severity', 'severity_display',
            'title', 'description', 'affected_users', 'affected_teams',
            'is_resolved', 'resolved_at', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']


