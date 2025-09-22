from rest_framework import serializers
from .models import Project, Task, TaskComment, TaskAttachment, TaskActivity, TimeLog


class ProjectSerializer(serializers.ModelSerializer):
    """Project serializer"""
    
    created_by = serializers.StringRelatedField(read_only=True)
    team = serializers.StringRelatedField(read_only=True)
    task_count = serializers.ReadOnlyField()
    completed_tasks = serializers.ReadOnlyField()
    progress_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Project
        fields = [
            'id', 'name', 'description', 'created_by', 'team',
            'start_date', 'end_date', 'is_active', 'task_count',
            'completed_tasks', 'progress_percentage', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ProjectCreateSerializer(serializers.ModelSerializer):
    """Project creation serializer"""
    
    class Meta:
        model = Project
        fields = ['name', 'description', 'team', 'start_date', 'end_date']
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class TaskSerializer(serializers.ModelSerializer):
    """Task serializer"""
    
    created_by = serializers.StringRelatedField(read_only=True)
    assigned_to = serializers.StringRelatedField(read_only=True)
    project = serializers.StringRelatedField(read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    is_overdue = serializers.ReadOnlyField()
    time_spent_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'project', 'created_by', 'assigned_to',
            'status', 'status_display', 'priority', 'priority_display',
            'category', 'category_display', 'due_date', 'estimated_hours',
            'actual_hours', 'tags', 'is_archived', 'is_overdue',
            'time_spent_percentage', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class TaskCreateSerializer(serializers.ModelSerializer):
    """Task creation serializer"""
    
    class Meta:
        model = Task
        fields = [
            'title', 'description', 'project', 'assigned_to', 'priority',
            'category', 'due_date', 'estimated_hours', 'tags'
        ]
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class TaskCommentSerializer(serializers.ModelSerializer):
    """Task comment serializer"""
    
    author = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = TaskComment
        fields = ['id', 'content', 'author', 'created_at', 'updated_at']
        read_only_fields = ['id', 'author', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)


class TaskAttachmentSerializer(serializers.ModelSerializer):
    """Task attachment serializer"""
    
    uploaded_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = TaskAttachment
        fields = [
            'id', 'file', 'filename', 'file_size', 'uploaded_by', 'uploaded_at'
        ]
        read_only_fields = ['id', 'filename', 'file_size', 'uploaded_by', 'uploaded_at']
    
    def create(self, validated_data):
        file = validated_data['file']
        validated_data['filename'] = file.name
        validated_data['file_size'] = file.size
        validated_data['uploaded_by'] = self.context['request'].user
        return super().create(validated_data)


class TaskActivitySerializer(serializers.ModelSerializer):
    """Task activity serializer"""
    
    user = serializers.StringRelatedField(read_only=True)
    action_display = serializers.CharField(source='get_action_display', read_only=True)
    
    class Meta:
        model = TaskActivity
        fields = [
            'id', 'task', 'user', 'action', 'action_display',
            'description', 'old_value', 'new_value', 'timestamp'
        ]
        read_only_fields = ['id', 'timestamp']


class TimeLogSerializer(serializers.ModelSerializer):
    """Time log serializer"""
    
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = TimeLog
        fields = ['id', 'task', 'user', 'hours', 'description', 'date', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class TaskDetailSerializer(TaskSerializer):
    """Detailed task serializer with related data"""
    
    comments = TaskCommentSerializer(many=True, read_only=True)
    attachments = TaskAttachmentSerializer(many=True, read_only=True)
    activities = TaskActivitySerializer(many=True, read_only=True)
    time_logs = TimeLogSerializer(many=True, read_only=True)
    
    class Meta(TaskSerializer.Meta):
        fields = TaskSerializer.Meta.fields + ['comments', 'attachments', 'activities', 'time_logs']


