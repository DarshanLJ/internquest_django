from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile, CompanyProfile

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'is_staff')
    list_filter = ('user_type', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('User Type', {'fields': ('user_type',)}),
    )

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'university', 'major', 'graduation_year', 'gpa')
    list_filter = ('university', 'major', 'graduation_year')
    search_fields = ('user__username', 'user__email', 'university', 'major')
    ordering = ('user__username',)

@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'company_name', 'industry', 'company_size', 'location')
    list_filter = ('industry', 'company_size')
    search_fields = ('user__username', 'company_name', 'industry', 'location')
    ordering = ('company_name',)
