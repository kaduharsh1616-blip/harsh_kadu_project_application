from django import forms
from .models import JobApplication

class ApplicationDetailsForm(forms.Form):
    experience_type = forms.ChoiceField(choices=[("Fresher","Fresher"),("Experienced","Experienced")])
    willing_to_relocate = forms.ChoiceField(choices=[("yes","Yes"),("no","No")])
    worked_on = forms.CharField(widget=forms.Textarea, required=False, label="What have you worked on?")

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ["resume"]
        widgets = {"resume": forms.ClearableFileInput(attrs={"accept": ".pdf"})}
    def clean_resume(self):
        f = self.cleaned_data["resume"]
        if not f.name.lower().endswith(".pdf"):
            raise forms.ValidationError("Please upload a PDF resume.")
        if f.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Resume must be 5 MB or smaller.")
        return f
