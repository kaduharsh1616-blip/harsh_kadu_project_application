from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from jobs.models import Job
from applications.models import JobApplication
from .forms import RegistrationForm
from .models import User, StudentProfile

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = User.objects.create_user(email=data["email"], password=data["password"],
                first_name=data["first_name"], last_name=data["last_name"], role="STUDENT",
                is_active=False)
            profile_fields = {k: data[k] for k in [
                "registration_number","first_name","last_name","date_of_birth","location",
                "education","cgpa","experience","skills","technical_skills","soft_skills",
                "hobbies","interests","desired_position","job_location","contact_number"]}
            StudentProfile.objects.create(user=user, **profile_fields)
            messages.success(request, "Registration submitted. Please wait for admin approval.")
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})

def student_login(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        user = authenticate(request, email=email, password=password)
        if user is not None and user.role == "STUDENT":
            login(request, user)
            return redirect("dashboard")
        if User.objects.filter(email__iexact=email, is_active=False).exists():
            messages.error(request, "Your account is waiting for admin approval.")
        else:
            messages.error(request, "Invalid email or password.")
    return render(request, "accounts/login.html")

@login_required
def dashboard(request):
    if request.user.role != "STUDENT":
        return redirect("/admin/")
    profile = getattr(request.user, "profile", None)
    jobs = Job.objects.filter(is_active=True).order_by("-created_at")[:6]
    applications = JobApplication.objects.filter(student=request.user).select_related("job").order_by("-applied_at")
    total_fields = 10
    completed = 0
    if profile:
        completed = sum(bool(getattr(profile, field)) for field in [
            "registration_number","first_name","date_of_birth","location","education",
            "cgpa","skills","technical_skills","desired_position","contact_number"])
    percentage = int(completed / total_fields * 100)
    return render(request, "accounts/dashboard.html", {
        "profile": profile, "jobs": jobs, "applications": applications,
        "profile_percentage": percentage, "job_count": Job.objects.filter(is_active=True).count(),
    })

@login_required
def student_logout(request):
    logout(request)
    return redirect("login")
