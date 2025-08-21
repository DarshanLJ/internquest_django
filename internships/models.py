from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()

class Category(models.Model):
    """Internship categories."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)  # For Bootstrap icons
    
    class Meta:
        verbose_name_plural = 'Categories'
    
    def __str__(self):
        return self.name

class Internship(models.Model):
    """Internship model."""
    
    class InternshipType(models.TextChoices):
        FULL_TIME = 'full_time', _('Full Time')
        PART_TIME = 'part_time', _('Part Time')
        REMOTE = 'remote', _('Remote')
        HYBRID = 'hybrid', _('Hybrid')
    
    class ExperienceLevel(models.TextChoices):
        ENTRY = 'entry', _('Entry Level')
        INTERMEDIATE = 'intermediate', _('Intermediate')
        ADVANCED = 'advanced', _('Advanced')
    
    class Status(models.TextChoices):
        ACTIVE = 'active', _('Active')
        INACTIVE = 'inactive', _('Inactive')
        CLOSED = 'closed', _('Closed')
    
    title = models.CharField(max_length=200)
    company = models.ForeignKey(User, on_delete=models.CASCADE, related_name='internships')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    requirements = models.TextField()
    responsibilities = models.TextField()
    benefits = models.TextField(blank=True)
    
    # Details
    internship_type = models.CharField(max_length=20, choices=InternshipType.choices, default=InternshipType.FULL_TIME)
    experience_level = models.CharField(max_length=20, choices=ExperienceLevel.choices, default=ExperienceLevel.ENTRY)
    duration = models.CharField(max_length=100)  # e.g., "3 months", "6 months"
    stipend = models.CharField(max_length=100, blank=True)  # e.g., "$2000/month", "Unpaid"
    
    # Location
    location = models.CharField(max_length=200)
    is_remote = models.BooleanField(default=False)
    
    # Status and visibility
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deadline = models.DateField(blank=True, null=True)
    
    # Application tracking
    max_applications = models.PositiveIntegerField(default=100)
    current_applications = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} at {self.company.company_profile.company_name}"
    
    @property
    def is_open(self):
        """Check if internship is still accepting applications."""
        return self.is_active and self.status == self.Status.ACTIVE and self.current_applications < self.max_applications
    
    @property
    def application_percentage(self):
        """Calculate application percentage."""
        if self.max_applications == 0:
            return 0
        return (self.current_applications / self.max_applications) * 100

class InternshipImage(models.Model):
    """Images for internships."""
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='internship_images/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Image for {self.internship.title}"

class InternshipTag(models.Model):
    """Tags for internships."""
    name = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default='#007bff')  # Hex color
    
    def __str__(self):
        return self.name

class InternshipTagRelation(models.Model):
    """Many-to-many relationship between internships and tags."""
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE)
    tag = models.ForeignKey(InternshipTag, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ['internship', 'tag']
    
    def __str__(self):
        return f"{self.internship.title} - {self.tag.name}"
