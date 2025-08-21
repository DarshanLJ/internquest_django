from django.urls import path
from . import views

urlpatterns = [
    # Public views
    path('', views.company_list, name='company_list'),
    path('<int:pk>/', views.company_detail, name='company_detail'),
    
    # Company dashboard views (require login)
    path('dashboard/', views.company_dashboard, name='company_dashboard'),
    path('applications/', views.company_applications, name='company_applications'),
    path('internships/', views.company_internships, name='company_internships'),
    path('analytics/', views.company_analytics, name='company_analytics'),
] 