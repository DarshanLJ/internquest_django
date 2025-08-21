from django.contrib import admin
from .models import Category, Internship

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name', 'description')
    ordering = ('name',)

@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'category', 'location', 'internship_type', 'is_featured', 'created_at')
    list_filter = ('category', 'internship_type', 'is_featured', 'is_remote', 'created_at')
    search_fields = ('title', 'company__company_profile__company_name', 'location', 'description')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'company', 'category', 'description')
        }),
        ('Details', {
            'fields': ('location', 'internship_type', 'requirements', 'responsibilities')
        }),
        ('Compensation & Duration', {
            'fields': ('salary_min', 'salary_max', 'duration', 'start_date', 'end_date')
        }),
        ('Application', {
            'fields': ('application_deadline', 'application_url', 'contact_email')
        }),
        ('Options', {
            'fields': ('is_remote', 'is_featured', 'is_active')
        }),
    )
