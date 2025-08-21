from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Fieldset

from .models import Application, Interview, Certificate

class ApplicationForm(forms.ModelForm):
    """Form for internship applications."""
    
    class Meta:
        model = Application
        fields = [
            'cover_letter', 'resume', 'portfolio_url', 'github_url', 'linkedin_url',
            'expected_salary', 'start_date', 'availability'
        ]
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Write a compelling cover letter explaining why you are interested in this internship and how your skills and experience make you a great candidate.'}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'availability': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your availability, including any constraints or preferences.'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Submit Application', css_class='btn btn-primary btn-lg'))
        self.helper.layout = Layout(
            Fieldset(
                'Cover Letter',
                'cover_letter',
            ),
            Fieldset(
                'Additional Information',
                Row(
                    Column('resume', css_class='form-group col-md-6'),
                    Column('expected_salary', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                Row(
                    Column('start_date', css_class='form-group col-md-6'),
                    Column('portfolio_url', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                Row(
                    Column('github_url', css_class='form-group col-md-6'),
                    Column('linkedin_url', css_class='form-group col-md-6'),
                    css_class='form-row'
                ),
                'availability',
            ),
        )

class InterviewForm(forms.ModelForm):
    """Form for scheduling interviews."""
    
    class Meta:
        model = Interview
        fields = [
            'interview_type', 'scheduled_date', 'duration', 'location', 'meeting_link',
            'interviewer_notes'
        ]
        widgets = {
            'scheduled_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'interviewer_notes': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Schedule Interview', css_class='btn btn-primary'))
        self.helper.layout = Layout(
            Row(
                Column('interview_type', css_class='form-group col-md-6'),
                Column('duration', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'scheduled_date',
            Row(
                Column('location', css_class='form-group col-md-6'),
                Column('meeting_link', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'interviewer_notes',
        )
    
    def clean_scheduled_date(self):
        """Validate interview date is in the future."""
        scheduled_date = self.cleaned_data.get('scheduled_date')
        if scheduled_date:
            from django.utils import timezone
            if scheduled_date <= timezone.now():
                raise forms.ValidationError('Interview must be scheduled for a future date and time.')
        return scheduled_date

class CertificateForm(forms.ModelForm):
    """Form for creating certificates."""
    
    class Meta:
        model = Certificate
        fields = [
            'completion_date', 'grade', 'supervisor_notes', 'skills_acquired',
            'projects_completed', 'total_hours'
        ]
        widgets = {
            'completion_date': forms.DateInput(attrs={'type': 'date'}),
            'supervisor_notes': forms.Textarea(attrs={'rows': 4}),
            'skills_acquired': forms.Textarea(attrs={'rows': 4}),
            'projects_completed': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Create Certificate', css_class='btn btn-primary'))
        self.helper.layout = Layout(
            Row(
                Column('completion_date', css_class='form-group col-md-6'),
                Column('grade', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'supervisor_notes',
            Row(
                Column('skills_acquired', css_class='form-group col-md-6'),
                Column('projects_completed', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'total_hours',
        )
    
    def clean_completion_date(self):
        """Validate completion date is not in the future."""
        completion_date = self.cleaned_data.get('completion_date')
        if completion_date:
            from django.utils import timezone
            if completion_date > timezone.now().date():
                raise forms.ValidationError('Completion date cannot be in the future.')
        return completion_date 