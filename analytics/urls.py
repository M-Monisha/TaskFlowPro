from django.urls import path
from . import views

urlpatterns = [
    # Dashboard metrics
    path('metrics/', views.DashboardMetricListView.as_view(), name='dashboard-metric-list'),
    path('dashboard/', views.analytics_dashboard, name='analytics-dashboard'),
    
    # Reports
    path('productivity-reports/', views.UserProductivityReportListView.as_view(), name='productivity-report-list'),
    path('team-reports/', views.TeamPerformanceReportListView.as_view(), name='team-report-list'),
    path('generate-productivity-report/', views.generate_productivity_report, name='generate-productivity-report'),
    
    # Insights
    path('insights/', views.BehavioralInsightListView.as_view(), name='behavioral-insight-list'),
    
    # Notifications
    path('notifications/', views.NotificationListView.as_view(), name='notification-list'),
    path('notifications/<int:pk>/', views.NotificationDetailView.as_view(), name='notification-detail'),
    path('notifications/<int:notification_id>/mark-read/', views.mark_notification_read, name='mark-notification-read'),
    
    # System alerts
    path('alerts/', views.SystemAlertListView.as_view(), name='system-alert-list'),
]


