from django.contrib import admin
from .models import Job
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("job_code", "company_name", "title", "min_cgpa", "location", "is_active")
    list_filter = ("is_active", "employment_type", "industry_type")
    search_fields = ("job_code", "company_name", "title")
