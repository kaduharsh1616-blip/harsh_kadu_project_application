from django import forms
from django.contrib.auth import get_user_model
from .models import StudentProfile
User = get_user_model()

class RegistrationForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput, min_length=8)
    registration_number = forms.CharField(max_length=30)
    first_name = forms.CharField(max_length=80)
    last_name = forms.CharField(max_length=80, required=False)
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    location = forms.CharField(max_length=120)
    education = forms.ChoiceField(choices=StudentProfile.EDUCATION_CHOICES)
    cgpa = forms.DecimalField(max_digits=4, decimal_places=2, min_value=0, max_value=10)
    experience = forms.ChoiceField(choices=[("Fresher","Fresher"),("Experienced","Experienced")])
    skills = forms.CharField(widget=forms.Textarea, required=False)
    technical_skills = forms.CharField(widget=forms.Textarea, required=False)
    soft_skills = forms.CharField(widget=forms.Textarea, required=False)
    hobbies = forms.CharField(required=False)
    interests = forms.CharField(required=False)
    desired_position = forms.CharField(required=False)
    job_location = forms.CharField(required=False)
    contact_number = forms.CharField(max_length=20)

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def clean_registration_number(self):
        value = self.cleaned_data["registration_number"]
        if StudentProfile.objects.filter(registration_number__iexact=value).exists():
            raise forms.ValidationError("This registration number is already used.")
        return value
