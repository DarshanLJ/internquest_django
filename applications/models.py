from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()

class Application(models.Model):
    """Application model for internship applications."""
    
    class Status(models.TextChoices):
        PENDING = 'pending', _('Pending')
        REVIEWING = 'reviewing', _('Under Review')
        SHORTLISTED = 'shortlisted', _('Shortlisted')
        INTERVIEW = 'interview', _('Interview Scheduled')
        ACCEPTED = 'accepted', _('Accepted')
        REJECTED = 'rejected', _('Rejected')
        WITHDRAWN = 'withdrawn', _('Withdrawn')
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    internship = models.ForeignKey('internships.Internship', on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    
    # Application details
    cover_letter = models.TextField()
    resume = models.FileField(upload_to='application_resumes/', blank=True, null=True)
    portfolio_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    
    # Additional information
    expected_salary = models.CharField(max_length=100, blank=True)
    start_date = models.DateField(blank=True, null=True)
    availability = models.TextField(blank=True)
    
    # Timestamps
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reviewed_at = models.DateTimeField(blank=True, null=True)
    
    # Company feedback
    company_notes = models.TextField(blank=True)
    interview_date = models.DateTimeField(blank=True, null=True)
    interview_location = models.CharField(max_length=200, blank=True)
    
    class Meta:
        unique_together = ['student', 'internship']
        ordering = ['-applied_at']
    
    def __str__(self):
        return f"{self.student.email} - {self.internship.title}"
    
    def save(self, *args, **kwargs):
        """Update internship application count when application is created."""
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        if is_new:
            # Increment application count
            self.internship.current_applications += 1
            self.internship.save()

class ApplicationStatus(models.Model):
    """Track application status changes."""
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='status_history')
    status = models.CharField(max_length=20, choices=Application.Status.choices)
    notes = models.TextField(blank=True)
    changed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    changed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-changed_at']
    
    def __str__(self):
        return f"{self.application} - {self.status}"

class Interview(models.Model):
    """Interview scheduling model."""
    
    class InterviewType(models.TextChoices):
        PHONE = 'phone', _('Phone Interview')
        VIDEO = 'video', _('Video Interview')
        IN_PERSON = 'in_person', _('In-Person Interview')
        TECHNICAL = 'technical', _('Technical Interview')
    
    class InterviewStatus(models.TextChoices):
        SCHEDULED = 'scheduled', _('Scheduled')
        COMPLETED = 'completed', _('Completed')
        CANCELLED = 'cancelled', _('Cancelled')
        RESCHEDULED = 'rescheduled', _('Rescheduled')
    
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='interview')
    interview_type = models.CharField(max_length=20, choices=InterviewType.choices)
    status = models.CharField(max_length=20, choices=InterviewStatus.choices, default=InterviewStatus.SCHEDULED)
    
    # Scheduling
    scheduled_date = models.DateTimeField()
    duration = models.IntegerField(help_text='Duration in minutes', default=60)
    location = models.CharField(max_length=200, blank=True)
    meeting_link = models.URLField(blank=True)
    
    # Notes
    interviewer_notes = models.TextField(blank=True)
    student_notes = models.TextField(blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Interview for {self.application}"

class Certificate(models.Model):
    """Certificate model for completed internships."""
    
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='certificate')
    certificate_number = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField(auto_now_add=True)
    completion_date = models.DateField()
    grade = models.CharField(max_length=10, blank=True)  # e.g., "A+", "Pass", "Excellent"
    supervisor_notes = models.TextField(blank=True)
    
    # Certificate details
    skills_acquired = models.TextField(blank=True)
    projects_completed = models.TextField(blank=True)
    total_hours = models.PositiveIntegerField(blank=True, null=True)
    
    def __str__(self):
        return f"Certificate {self.certificate_number} - {self.application.student.email}"
    
    def save(self, *args, **kwargs):
        """Generate certificate number if not provided."""
        if not self.certificate_number:
            import uuid
            self.certificate_number = f"CERT-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
