from django.urls import path
from . import views

urlpatterns = [
    # Application views
    path('apply/<int:internship_id>/', views.apply_internship, name='apply_internship'),
    path('detail/<int:pk>/', views.application_detail, name='application_detail'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('update-status/<int:pk>/', views.update_application_status, name='update_application_status'),
    path('withdraw/<int:pk>/', views.withdraw_application, name='withdraw_application'),
    
    # Interview views
    path('schedule-interview/<int:pk>/', views.schedule_interview, name='schedule_interview'),
    path('interview/<int:pk>/', views.interview_detail, name='interview_detail'),
    path('update-interview/<int:pk>/', views.update_interview, name='update_interview'),
    
    # Certificate views
    path('create-certificate/<int:pk>/', views.create_certificate, name='create_certificate'),
    path('certificate/<int:pk>/', views.certificate_detail, name='certificate_detail'),
] 