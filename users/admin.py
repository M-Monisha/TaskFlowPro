from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import User, UserActivity, Team


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Enhanced Custom User admin with better display and functionality"""
    
    list_display = ('username', 'email', 'full_name', 'role', 'is_active', 'created_at', 'profile_actions')
    list_filter = ('role', 'is_active', 'is_staff', 'created_at', 'department')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone_number')
    ordering = ('-created_at',)
    list_per_page = 25
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Profile Information', {
            'fields': ('role', 'phone_number', 'department', 'profile_picture', 'bio', 'date_of_birth', 'address', 'occupation', 'emergency_contact', 'skills', 'linkedin_url', 'github_url')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Profile Information', {
            'fields': ('email', 'role', 'phone_number', 'department', 'first_name', 'last_name')
        }),
    )
    
    def full_name(self, obj):
        """Display full name"""
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = 'Full Name'
    
    def profile_actions(self, obj):
        """Add custom action buttons"""
        return format_html(
            '<a class="button" href="{}" target="_blank">View Profile</a>',
            f'/admin/users/user/{obj.id}/change/'
        )
    profile_actions.short_description = 'Actions'


@admin.register(UserActivity)
class UserActivityAdmin(admin.ModelAdmin):
    """User Activity admin"""
    
    list_display = ('user', 'action', 'timestamp', 'ip_address')
    list_filter = ('action', 'timestamp', 'user__role')
    search_fields = ('user__username', 'user__email', 'description')
    readonly_fields = ('timestamp',)
    ordering = ('-timestamp',)


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    """Team admin"""
    
    list_display = ('name', 'scrum_master', 'member_count', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'description', 'scrum_master__username')
    filter_horizontal = ('members',)
    ordering = ('-created_at',)