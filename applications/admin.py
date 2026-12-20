from django.contrib import admin
from .models import JobApplication
@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("student", "job", "status", "applied_at")
    list_filter = ("status", "job")
    search_fields = ("student__email", "job__job_code", "job__company_name")
    list_editable = ("status",)
