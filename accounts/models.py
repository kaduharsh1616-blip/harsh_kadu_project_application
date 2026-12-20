from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
    use_in_migrations = True
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("role", "ADMIN")
        return self.create_user(email, password, **extra_fields)

class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    ROLE_CHOICES = [("STUDENT", "Student"), ("ADMIN", "Admin")]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="STUDENT")
    is_active = models.BooleanField(default=False)  # students wait for admin approval
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = UserManager()
    def __str__(self):
        return self.email

class StudentProfile(models.Model):
    EDUCATION_CHOICES = [
        ("10th", "10th"), ("12th", "12th"), ("Graduation", "Graduation"),
        ("Post Graduation", "Post Graduation"), ("Other", "Other"),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    registration_number = models.CharField(max_length=30, unique=True)
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80, blank=True)
    date_of_birth = models.DateField()
    location = models.CharField(max_length=120)
    education = models.CharField(max_length=30, choices=EDUCATION_CHOICES)
    cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0)
    experience = models.CharField(max_length=30, default="Fresher")
    skills = models.TextField(blank=True, help_text="Comma-separated skills")
    technical_skills = models.TextField(blank=True)
    soft_skills = models.TextField(blank=True)
    hobbies = models.TextField(blank=True)
    interests = models.TextField(blank=True)
    desired_position = models.CharField(max_length=120, blank=True)
    job_location = models.CharField(max_length=120, blank=True)
    contact_number = models.CharField(max_length=20)
    def __str__(self):
        return f"{self.registration_number} - {self.first_name} {self.last_name}"
