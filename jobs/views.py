from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Job
from applications.models import JobApplication

@login_required
def job_list(request):
    jobs = Job.objects.filter(is_active=True).order_by("-created_at")
    applied_ids = JobApplication.objects.filter(student=request.user).values_list("job_id", flat=True)
    return render(request, "jobs/job_list.html", {"jobs": jobs, "applied_ids": applied_ids})

@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    already_applied = JobApplication.objects.filter(student=request.user, job=job).exists()
    return render(request, "jobs/job_detail.html", {"job": job, "already_applied": already_applied})
