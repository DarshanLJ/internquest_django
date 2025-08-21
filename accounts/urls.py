from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/student/', views.StudentSignUpView.as_view(), name='student_signup'),
    path('signup/company/', views.CompanySignUpView.as_view(), name='company_signup'),
    
    # Password reset
    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='registration/password_reset.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), name='password_reset_complete'),
    
    # Dashboard and profile
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('company-profile/', views.company_profile, name='company_profile'),
    
    # Student-specific URLs
    path('applications/', views.my_applications, name='my_applications'),
    path('bookmarks/', views.my_bookmarks, name='my_bookmarks'),
    
    # Company-specific URLs  
    path('my-internships/', views.my_internships, name='my_internships'),
    path('company-applications/', views.company_applications, name='company_applications'),
] 