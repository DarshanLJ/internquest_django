from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'internship', 'status', 'applied_at')
    list_filter = ('status', 'applied_at', 'internship__category')
    search_fields = ('student__username', 'internship__title', 'internship__company__company_profile__company_name')
    ordering = ('-applied_at',)
    date_hierarchy = 'applied_at'
    
    fieldsets = (
        ('Application Info', {
            'fields': ('student', 'internship', 'status')
        }),
        ('Application Details', {
            'fields': ('cover_letter', 'resume', 'portfolio_url', 'github_url', 'linkedin_url')
        }),
        ('Additional Info', {
            'fields': ('experience', 'skills', 'expected_salary', 'availability')
        }),
    )
