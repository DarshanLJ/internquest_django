from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Fieldset

from .models import Internship, Category, InternshipTag

class InternshipForm(forms.ModelForm):
    """Form for creating and editing internships."""
    
    class Meta:
        model = Internship
        fields = [
            'title', 'category', 'description', 'requirements', 'responsibilities',
            'benefits', 'internship_type', 'experience_level', 'duration', 'stipend',
            'location', 'is_remote', 'deadline', 'max_applications'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6}),
            'requirements': forms.Textarea(attrs={'rows': 6}),
            'responsibilities': forms.Textarea(attrs={'rows': 6}),
            'benefits': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Save Internship', css_class='btn btn-primary'))
        self.helper.layout = Layout(
            Fieldset(
                'Basic Information',
                Row(
                    Column('title', css_class='form-group col-md-8'),
                    Column('category', css_class='form-group col-md-4'),
                    css_class='form-row'
                ),
                'description',
            ),
            Fieldset(
                'Requirements & Responsibilities',
                Row(
                    Column('requirements', css_class='form-group col-md-6'),
                    Column('responsibilities', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
            ),
            Fieldset(
                'Details',
                Row(
                    Column('internship_type', css_class='form-group col-md-6'),
                    Column('experience_level', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                Row(
                    Column('duration', css_class='form-group col-md-6'),
                    Column('stipend', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                Row(
                    Column('location', css_class='form-group col-md-6'),
                    Column('is_remote', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                Row(
                    Column('deadline', css_class='form-group col-md-6'),
                    Column('max_applications', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
            ),
            Fieldset(
                'Benefits',
                'benefits',
            ),
        )
    
    def clean_deadline(self):
        """Validate deadline is in the future."""
        deadline = self.cleaned_data.get('deadline')
        if deadline:
            from django.utils import timezone
            if deadline < timezone.now().date():
                raise forms.ValidationError('Deadline must be in the future.')
        return deadline
    
    def clean_max_applications(self):
        """Validate max applications is positive."""
        max_applications = self.cleaned_data.get('max_applications')
        if max_applications and max_applications <= 0:
            raise forms.ValidationError('Maximum applications must be greater than 0.')
        return max_applications 