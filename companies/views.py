from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.db import models

from accounts.models import CompanyProfile
from accounts.models import User
from internships.models import Internship
from applications.models import Application

def company_list(request):
    """List all companies."""
    companies = User.objects.filter(user_type=User.UserType.COMPANY, is_active=True)
    
    # Filtering
    industry = request.GET.get('industry')
    location = request.GET.get('location')
    
    if industry:
        companies = companies.filter(company_profile__industry__icontains=industry)
    if location:
        companies = companies.filter(company_profile__location__icontains=location)
    
    context = {
        'companies': companies,
    }
    return render(request, 'companies/company_list.html', context)

def company_detail(request, pk):
    """View company details."""
    company = get_object_or_404(User, pk=pk, user_type=User.UserType.COMPANY)
    active_internships = Internship.objects.filter(company=company, is_active=True)
    total_applications = Application.objects.filter(internship__company=company).count()
    
    context = {
        'company': company,
        'active_internships': active_internships,
        'total_applications': total_applications,
    }
    return render(request, 'companies/company_detail.html', context)

@login_required
def company_dashboard(request):
    """Company dashboard."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can access this dashboard.')
        return redirect('dashboard')
    
    company = request.user
    internships = Internship.objects.filter(company=company).order_by('-created_at')
    applications = Application.objects.filter(internship__company=company).order_by('-applied_at')
    
    # Statistics
    total_internships = internships.count()
    active_internships = internships.filter(is_active=True).count()
    total_applications = applications.count()
    pending_applications = applications.filter(status='pending').count()
    
    context = {
        'company': company,
        'internships': internships[:5],  # Recent internships
        'applications': applications[:10],  # Recent applications
        'total_internships': total_internships,
        'active_internships': active_internships,
        'total_applications': total_applications,
        'pending_applications': pending_applications,
    }
    return render(request, 'companies/company_dashboard.html', context)

@login_required
def company_applications(request):
    """List all applications for company's internships."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view applications.')
        return redirect('dashboard')
    
    applications = Application.objects.filter(internship__company=request.user).order_by('-applied_at')
    
    # Filtering
    status = request.GET.get('status')
    internship_id = request.GET.get('internship')
    
    if status:
        applications = applications.filter(status=status)
    if internship_id:
        applications = applications.filter(internship_id=internship_id)
    
    # Get company's internships for filter
    internships = Internship.objects.filter(company=request.user)
    
    context = {
        'applications': applications,
        'internships': internships,
    }
    return render(request, 'companies/company_applications.html', context)

@login_required
def company_internships(request):
    """List all internships created by the company."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view their internships.')
        return redirect('dashboard')
    
    internships = Internship.objects.filter(company=request.user).order_by('-created_at')
    
    context = {
        'internships': internships,
    }
    return render(request, 'companies/company_internships.html', context)

@login_required
def company_analytics(request):
    """Company analytics and reports."""
    if request.user.user_type != User.UserType.COMPANY:
        messages.error(request, 'Only companies can view analytics.')
        return redirect('dashboard')
    
    company = request.user
    internships = Internship.objects.filter(company=company)
    applications = Application.objects.filter(internship__company=company)
    
    # Analytics data
    total_internships = internships.count()
    active_internships = internships.filter(is_active=True).count()
    total_applications = applications.count()
    
    # Application status breakdown
    status_counts = {}
    for status, label in Application.Status.choices:
        status_counts[label] = applications.filter(status=status).count()
    
    # Top internships by applications
    top_internships = internships.annotate(
        application_count=models.Count('applications')
    ).order_by('-application_count')[:5]
    
    context = {
        'company': company,
        'total_internships': total_internships,
        'active_internships': active_internships,
        'total_applications': total_applications,
        'status_counts': status_counts,
        'top_internships': top_internships,
    }
    return render(request, 'companies/company_analytics.html', context)
