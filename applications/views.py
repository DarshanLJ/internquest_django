from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.utils import timezone

from .models import Application, ApplicationStatus, Interview, Certificate
from .forms import ApplicationForm, InterviewForm, CertificateForm
from accounts.models import User
from internships.models import Internship

@login_required
def apply_internship(request, internship_id):
    """Apply for an internship."""
    if request.user.user_type != User.UserType.STUDENT:
        messages.error(request, 'Only students can apply for internships.')
        return redirect('internship_detail', pk=internship_id)
    
    internship = get_object_or_404(Internship, id=internship_id)
    
    # Check if already applied
    if Application.objects.filter(student=request.user, internship=internship).exists():
        messages.warning(request, 'You have already applied for this internship.')
        return redirect('internship_detail', pk=internship_id)
    
    # Check if internship is still accepting applications
    if not internship.is_open:
        messages.error(request, 'This internship is no longer accepting applications.')
        return redirect('internship_detail', pk=internship_id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.student = request.user
            application.internship = internship
            application.save()
            
            # Create initial status
            ApplicationStatus.objects.create(
                application=application,
                status=Application.Status.PENDING,
                changed_by=request.user,
                notes='Application submitted'
            )
            
            messages.success(request, 'Application submitted successfully!')
            return redirect('application_detail', pk=application.pk)
    else:
        form = ApplicationForm()
    
    context = {
        'form': form,
        'internship': internship,
    }
    return render(request, 'applications/apply.html', context)

@login_required
def application_detail(request, pk):
    """View application details."""
    application = get_object_or_404(Application, pk=pk)
    
    # Check permissions
    if request.user != application.student and request.user != application.internship.company:
        messages.error(request, 'You do not have permission to view this application.')
        return redirect('dashboard')
    
    context = {
        'application': application,
    }
    return render(request, 'applications/application_detail.html', context)

@login_required
def my_applications(request):
    """List user's applications."""
    if request.user.user_type == User.UserType.STUDENT:
        applications = Application.objects.filter(student=request.user)
    elif request.user.user_type == User.UserType.COMPANY:
        applications = Application.objects.filter(internship__company=request.user)
    else:
        messages.error(request, 'Invalid user type.')
        return redirect('dashboard')
    
    context = {
        'applications': applications,
    }
    return render(request, 'applications/my_applications.html', context)

@login_required
def update_application_status(request, pk):
    """Update application status (company only)."""
    application = get_object_or_404(Application, pk=pk)
    
    if request.user != application.internship.company:
        messages.error(request, 'You can only update applications for your internships.')
        return redirect('application_detail', pk=pk)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        notes = request.POST.get('notes', '')
        
        if new_status in dict(Application.Status.choices):
            application.status = new_status
            application.reviewed_at = timezone.now()
            application.save()
            
            # Create status history
            ApplicationStatus.objects.create(
                application=application,
                status=new_status,
                changed_by=request.user,
                notes=notes
            )
            
            messages.success(request, f'Application status updated to {new_status}.')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('application_detail', pk=pk)

@login_required
def withdraw_application(request, pk):
    """Withdraw application (student only)."""
    application = get_object_or_404(Application, pk=pk)
    
    if request.user != application.student:
        messages.error(request, 'You can only withdraw your own applications.')
        return redirect('application_detail', pk=pk)
    
    if application.status in [Application.Status.ACCEPTED, Application.Status.REJECTED]:
        messages.error(request, 'Cannot withdraw application in current status.')
        return redirect('application_detail', pk=pk)
    
    if request.method == 'POST':
        application.status = Application.Status.WITHDRAWN
        application.save()
        
        ApplicationStatus.objects.create(
            application=application,
            status=Application.Status.WITHDRAWN,
            changed_by=request.user,
            notes='Application withdrawn by student'
        )
        
        messages.success(request, 'Application withdrawn successfully.')
        return redirect('my_applications')
    
    context = {
        'application': application,
    }
    return render(request, 'applications/withdraw_confirm.html', context)

@login_required
def schedule_interview(request, pk):
    """Schedule interview for application (company only)."""
    application = get_object_or_404(Application, pk=pk)
    
    if request.user != application.internship.company:
        messages.error(request, 'You can only schedule interviews for your internships.')
        return redirect('application_detail', pk=pk)
    
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.application = application
            interview.save()
            
            # Update application status
            application.status = Application.Status.INTERVIEW
            application.save()
            
            ApplicationStatus.objects.create(
                application=application,
                status=Application.Status.INTERVIEW,
                changed_by=request.user,
                notes=f'Interview scheduled for {interview.scheduled_date}'
            )
            
            messages.success(request, 'Interview scheduled successfully!')
            return redirect('application_detail', pk=pk)
    else:
        form = InterviewForm()
    
    context = {
        'form': form,
        'application': application,
    }
    return render(request, 'applications/schedule_interview.html', context)

@login_required
def interview_detail(request, pk):
    """View interview details."""
    interview = get_object_or_404(Interview, pk=pk)
    application = interview.application
    
    # Check permissions
    if request.user != application.student and request.user != application.internship.company:
        messages.error(request, 'You do not have permission to view this interview.')
        return redirect('dashboard')
    
    context = {
        'interview': interview,
        'application': application,
    }
    return render(request, 'applications/interview_detail.html', context)

@login_required
def update_interview(request, pk):
    """Update interview details."""
    interview = get_object_or_404(Interview, pk=pk)
    application = interview.application
    
    if request.user != application.internship.company:
        messages.error(request, 'You can only update interviews for your internships.')
        return redirect('interview_detail', pk=pk)
    
    if request.method == 'POST':
        form = InterviewForm(request.POST, instance=interview)
        if form.is_valid():
            form.save()
            messages.success(request, 'Interview updated successfully!')
            return redirect('interview_detail', pk=pk)
    else:
        form = InterviewForm(instance=interview)
    
    context = {
        'form': form,
        'interview': interview,
        'application': application,
    }
    return render(request, 'applications/interview_form.html', context)

@login_required
def create_certificate(request, pk):
    """Create certificate for completed internship (company only)."""
    application = get_object_or_404(Application, pk=pk)
    
    if request.user != application.internship.company:
        messages.error(request, 'You can only create certificates for your internships.')
        return redirect('application_detail', pk=pk)
    
    if application.status != Application.Status.ACCEPTED:
        messages.error(request, 'Can only create certificates for accepted applications.')
        return redirect('application_detail', pk=pk)
    
    if Certificate.objects.filter(application=application).exists():
        messages.warning(request, 'Certificate already exists for this application.')
        return redirect('application_detail', pk=pk)
    
    if request.method == 'POST':
        form = CertificateForm(request.POST)
        if form.is_valid():
            certificate = form.save(commit=False)
            certificate.application = application
            certificate.save()
            
            messages.success(request, 'Certificate created successfully!')
            return redirect('application_detail', pk=pk)
    else:
        form = CertificateForm()
    
    context = {
        'form': form,
        'application': application,
    }
    return render(request, 'applications/create_certificate.html', context)

@login_required
def certificate_detail(request, pk):
    """View certificate details."""
    certificate = get_object_or_404(Certificate, pk=pk)
    application = certificate.application
    
    # Check permissions
    if request.user != application.student and request.user != application.internship.company:
        messages.error(request, 'You do not have permission to view this certificate.')
        return redirect('dashboard')
    
    context = {
        'certificate': certificate,
        'application': application,
    }
    return render(request, 'applications/certificate_detail.html', context)
