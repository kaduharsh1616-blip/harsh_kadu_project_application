from django.db import models
class Job(models.Model):
    EMPLOYMENT_CHOICES = [("Full-time","Full-time"),("Internship","Internship"),("Contract","Contract")]
    job_code = models.CharField(max_length=30, unique=True)
    company_name = models.CharField(max_length=120)
    title = models.CharField(max_length=120)
    vacancies = models.PositiveIntegerField(default=1)
    location = models.CharField(max_length=120)
    package = models.CharField(max_length=80, blank=True)
    min_cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    required_skills = models.TextField(blank=True, help_text="Comma-separated; all are required")
    good_to_have_skills = models.TextField(blank=True)
    description = models.TextField()
    responsibilities = models.TextField(blank=True)
    industry_type = models.CharField(max_length=100, blank=True)
    department = models.CharField(max_length=100, blank=True)
    role = models.CharField(max_length=100, blank=True)
    employment_type = models.CharField(max_length=20, choices=EMPLOYMENT_CHOICES, default="Full-time")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.company_name} - {self.title}"
