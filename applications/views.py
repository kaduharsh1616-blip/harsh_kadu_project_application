from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.core.exceptions import ValidationError
from accounts.models import StudentProfile
from jobs.models import Job
from .models import JobApplication
from .forms import ApplicationDetailsForm, ResumeUploadForm

def check_eligibility(profile, job):
    reasons = []
    if profile.cgpa < job.min_cgpa:
        reasons.append(f"Your CGPA ({profile.cgpa}) is below the required CGPA ({job.min_cgpa}).")
    student_skills = {s.strip().lower() for s in (profile.skills + "," + profile.technical_skills).split(",") if s.strip()}
    required = {s.strip().lower() for s in job.required_skills.split(",") if s.strip()}
    missing = sorted(required - student_skills)
    if missing:
        reasons.append("Missing required skills: " + ", ".join(missing))
    return reasons

@login_required
def apply_job(request, pk):
    if request.user.role != "STUDENT":
        return redirect("/admin/")
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if JobApplication.objects.filter(student=request.user, job=job).exists():
        messages.info(request, "You have already applied for this job.")
        return redirect("my_applications")
    try:
        profile = request.user.profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Please complete your student profile first.")
        return redirect("dashboard")

    if request.method == "POST":
        form = ApplicationDetailsForm(request.POST)
        if form.is_valid():
            reasons = check_eligibility(profile, job)
            if reasons:
                return render(request, "applications/not_eligible.html", {"job": job, "reasons": reasons})
            request.session[f"application_{job.pk}"] = {
                "experience_type": form.cleaned_data["experience_type"],
                "willing_to_relocate": form.cleaned_data["willing_to_relocate"] == "yes",
                "worked_on": form.cleaned_data["worked_on"],
            }
            return redirect("upload_resume", pk=job.pk)
    else:
        form = ApplicationDetailsForm(initial={"experience_type": profile.experience})
    return render(request, "applications/apply.html", {"job": job, "form": form})

@login_required
def upload_resume(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    session_key = f"application_{job.pk}"
    details = request.session.get(session_key)
    if not details:
        return redirect("apply_job", pk=job.pk)
    if JobApplication.objects.filter(student=request.user, job=job).exists():
        request.session.pop(session_key, None)
        return redirect("my_applications")
    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.student = request.user
            application.job = job
            application.experience_type = details["experience_type"]
            application.willing_to_relocate = details["willing_to_relocate"]
            application.worked_on = details["worked_on"]
            application.save()
            request.session.pop(session_key, None)
            messages.success(request, "Application submitted successfully.")
            return redirect("my_applications")
    else:
        form = ResumeUploadForm()
    return render(request, "applications/upload_resume.html", {"job": job, "form": form})

@login_required
def my_applications(request):
    applications = JobApplication.objects.filter(student=request.user).select_related("job")
    return render(request, "applications/my_applications.html", {"applications": applications})
