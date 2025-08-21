from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import CreateView, UpdateView, DetailView, ListView
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import JsonResponse
from django.contrib.auth import login
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import send_mail
from django.conf import settings

from .models import User, StudentProfile, CompanyProfile, Bookmark
from .forms import StudentSignUpForm, CompanySignUpForm, UserUpdateForm, StudentProfileForm, CompanyProfileForm
from internships.models import Internship
from applications.models import Application

def home(request):
    """Home page view."""
    featured_internships = Internship.objects.filter(is_active=True, is_featured=True)[:6]
    recent_internships = Internship.objects.filter(is_active=True).order_by('-created_at')[:6]
    
    context = {
        'featured_internships': featured_internships,
        'recent_internships': recent_internships,
    }
    return render(request, 'home.html', context)

def about(request):
    """About page view."""
    return render(request, 'about.html')

def contact(request):
    """Contact page view."""
    if request.method == 'POST':
        # Handle contact form submission
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Send email (in production, use proper email backend)
        messages.success(request, 'Thank you for your message! We will get back to you soon.')
        return redirect('contact')
    
    return render(request, 'contact.html')

class StudentSignUpView(CreateView):
    """Student registration view."""
    model = User
    form_class = StudentSignUpForm
    template_name = 'registration/student_signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        user = form.save(commit=False)
        user.user_type = User.UserType.STUDENT
        user.save()
        
        # Create student profile
        StudentProfile.objects.create(user=user)
        
        messages.success(self.request, 'Account created successfully! Please check your email to verify your account.')
        return super().form_valid(form)

class CompanySignUpView(CreateView):
    """Company registration view."""
    model = User
    form_class = CompanySignUpForm
    template_name = 'registration/company_signup.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        user = form.save(commit=False)
        user.user_type = User.UserType.COMPANY
        user.save()
        
        # Create company profile
        CompanyProfile.objects.create(user=user)
        
        messages.success(self.request, 'Account created successfully! Please check your email to verify your account.')
        return super().form_valid(form)

@login_required
def dashboard(request):
    """User dashboard based on user type."""
    if request.user.user_type == User.UserType.STUDENT:
        return student_dashboard(request)
    elif request.user.user_type == User.UserType.COMPANY:
        return company_dashboard(request)
    elif request.user.user_type == User.UserType.ADMIN:
        return admin_dashboard(request)
    else:
        return redirect('home')

def student_dashboard(request):
    """Student dashboard view."""
    student = request.user
    applications = Application.objects.filter(student=student).order_by('-applied_at')
    bookmarks = Bookmark.objects.filter(student=student).order_by('-created_at')
    recent_internships = Internship.objects.filter(is_active=True).order_by('-created_at')[:5]
    
    context = {
        'applications': applications,
        'bookmarks': bookmarks,
        'recent_internships': recent_internships,
    }
    return render(request, 'dashboard/student_dashboard.html', context)

def company_dashboard(request):
    """Company dashboard view."""
    company = request.user
    company_internships = Internship.objects.filter(company=company).order_by('-created_at')
    applications = Application.objects.filter(internship__company=company).order_by('-applied_at')
    
    context = {
        'company_internships': company_internships,
        'applications': applications,
    }
    return render(request, 'dashboard/company_dashboard.html', context)

def admin_dashboard(request):
    """Admin dashboard view."""
    if not request.user.is_staff:
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    total_users = User.objects.count()
    total_internships = Internship.objects.count()
    total_applications = Application.objects.count()
    
    context = {
        'total_users': total_users,
        'total_internships': total_internships,
        'total_applications': total_applications,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)

@login_required
def profile(request):
    """User profile view."""
    if request.user.user_type == User.UserType.STUDENT:
        return student_profile(request)
    elif request.user.user_type == User.UserType.COMPANY:
        return company_profile(request)
    else:
        return redirect('dashboard')

def student_profile(request):
    """Student profile view."""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        profile_form = StudentProfileForm(request.POST, request.FILES, instance=request.user.student_profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = StudentProfileForm(instance=request.user.student_profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'profile/student_profile.html', context)

def company_profile(request):
    """Company profile view."""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        profile_form = CompanyProfileForm(request.POST, request.FILES, instance=request.user.company_profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = CompanyProfileForm(instance=request.user.company_profile)
    
    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'profile/company_profile.html', context)

@login_required
def bookmark_internship(request, internship_id):
    """Bookmark/unbookmark an internship."""
    if request.user.user_type != User.UserType.STUDENT:
        return JsonResponse({'error': 'Only students can bookmark internships'}, status=403)
    
    internship = get_object_or_404(Internship, id=internship_id)
    bookmark, created = Bookmark.objects.get_or_create(
        student=request.user,
        internship=internship
    )
    
    if not created:
        bookmark.delete()
        return JsonResponse({'status': 'unbookmarked'})
    
    return JsonResponse({'status': 'bookmarked'})

@login_required
def my_applications(request):
    """View student's applications."""
    if request.user.user_type != User.UserType.STUDENT:
        messages.error(request, 'Only students can view applications.')
        return redirect('home')
    
    applications = Application.objects.filter(student=request.user).order_by('-applied_at')
    
    context = {
        'applications': applications,
        'title': 'My Applications',
    }
    return render(request, 'applications/my_applications.html', context)

@login_required
def my_bookmarks(request):
    """View student's bookmarked internships."""
    if request.user.user_type != User.UserType.STUDENT:
        messages.error(request, 'Only students can view bookmarks.')
        return redirect('home')
    
    bookmarks = Bookmark.objects.filter(student=request.user).order_by('-created_at')
    
    context = {
        'bookmarks': bookmarks,
        'title': 'My Bookmarks',
    }
    return render(request, 'accounts/my_bookmarks.html', context)

@login_required
def my_internships(request):
    """View company's posted internships."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view their internships.')
        return redirect('home')
    
    internships = Internship.objects.filter(company=request.user).order_by('-created_at')
    
    context = {
        'internships': internships,
        'title': 'My Internships',
    }
    return render(request, 'internships/my_internships.html', context)

@login_required
def company_applications(request):
    """View applications for company's internships."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view applications.')
        return redirect('home')
    
    applications = Application.objects.filter(internship__company=request.user).order_by('-applied_at')
    
    context = {
        'applications': applications,
        'title': 'Applications Received',
    }
    return render(request, 'applications/company_applications.html', context)
