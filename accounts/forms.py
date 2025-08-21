from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth import get_user_model
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column

from .models import StudentProfile, CompanyProfile

User = get_user_model()

class StudentSignUpForm(UserCreationForm):
    """Student registration form."""
    
    class Meta:
        model = User
        fields = ('email', 'username', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Sign Up'))
        self.helper.layout = Layout(
            Row(
                Column('email', css_class='form-group col-md-6'),
                Column('username', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('first_name', css_class='form-group col-md-6'),
                Column('last_name', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('password1', css_class='form-group col-md-6'),
                Column('password2', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
        )

class CompanySignUpForm(UserCreationForm):
    """Company registration form."""
    
    class Meta:
        model = User
        fields = ('email', 'username', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Sign Up'))
        self.helper.layout = Layout(
            Row(
                Column('email', css_class='form-group col-md-6'),
                Column('username', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('first_name', css_class='form-group col-md-6'),
                Column('last_name', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('password1', css_class='form-group col-md-6'),
                Column('password2', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
        )

class UserUpdateForm(forms.ModelForm):
    """User update form."""
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'profile_picture', 'bio')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Update Profile'))
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='form-group col-md-6'),
                Column('last_name', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('email', css_class='form-group col-md-6'),
                Column('phone', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'profile_picture',
            'bio',
        )

class StudentProfileForm(forms.ModelForm):
    """Student profile update form."""
    
    class Meta:
        model = StudentProfile
        fields = ('university', 'major', 'graduation_year', 'gpa', 'skills', 'resume', 'linkedin_url', 'github_url', 'portfolio_url')
        widgets = {
            'graduation_year': forms.NumberInput(attrs={'min': 2020, 'max': 2030}),
            'gpa': forms.NumberInput(attrs={'min': 0, 'max': 4, 'step': 0.01}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Update Profile'))
        self.helper.layout = Layout(
            Row(
                Column('university', css_class='form-group col-md-6'),
                Column('major', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('graduation_year', css_class='form-group col-md-6'),
                Column('gpa', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'skills',
            'resume',
            Row(
                Column('linkedin_url', css_class='form-group col-md-4'),
                Column('github_url', css_class='form-group col-md-4'),
                Column('portfolio_url', css_class='form-group col-md-4'),
                css_class='form-row'
            ),
        )

class CompanyProfileForm(forms.ModelForm):
    """Company profile update form."""
    
    class Meta:
        model = CompanyProfile
        fields = ('company_name', 'industry', 'company_size', 'website', 'description', 'logo', 'founded_year', 'location')
        widgets = {
            'founded_year': forms.NumberInput(attrs={'min': 1900, 'max': 2024}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Update Profile'))
        self.helper.layout = Layout(
            Row(
                Column('company_name', css_class='form-group col-md-6'),
                Column('industry', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('company_size', css_class='form-group col-md-6'),
                Column('website', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            Row(
                Column('founded_year', css_class='form-group col-md-6'),
                Column('location', css_class='form-group col-md-6'),
                css_class='form-row'
            ),
            'logo',
            'description',
        )

class ContactForm(forms.Form):
    """Contact form."""
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    subject = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.add_input(Submit('submit', 'Send Message', css_class='btn btn-primary')) 