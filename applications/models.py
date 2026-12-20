from django.conf import settings
from django.db import models
from jobs.models import Job

class JobApplication(models.Model):
    STATUS_CHOICES = [("Pending","Pending"),("Reviewing","Reviewing"),("Selected","Selected"),("Rejected","Rejected")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="job_applications")
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    experience_type = models.CharField(max_length=30)
    willing_to_relocate = models.BooleanField(default=False)
    worked_on = models.TextField(blank=True)
    resume = models.FileField(upload_to="resumes/")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    applied_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["student", "job"], name="unique_student_job_application")]
        ordering = ["-applied_at"]
    def __str__(self):
        return f"{self.student.email} - {self.job.job_code}"
