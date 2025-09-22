from django.urls import path
from . import views

urlpatterns = [
    # Project management
    path('projects/', views.ProjectListCreateView.as_view(), name='project-list-create'),
    path('projects/<int:pk>/', views.ProjectDetailView.as_view(), name='project-detail'),
    
    # Task management
    path('tasks/', views.TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task-detail'),
    path('tasks/<int:task_id>/assign/', views.assign_task, name='assign-task'),
    path('dashboard/', views.task_dashboard, name='task-dashboard'),
    
    # Task comments
    path('tasks/<int:task_id>/comments/', views.TaskCommentListCreateView.as_view(), name='task-comment-list-create'),
    
    # Task attachments
    path('tasks/<int:task_id>/attachments/', views.TaskAttachmentListCreateView.as_view(), name='task-attachment-list-create'),
    
    # Time logging
    path('tasks/<int:task_id>/time-logs/', views.TimeLogListCreateView.as_view(), name='time-log-list-create'),
]


