from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import StudentProfile
User = get_user_model()

@admin.action(description="Approve selected student accounts")
def approve_students(modeladmin, request, queryset):
    queryset.filter(role="STUDENT").update(is_active=True)

@admin.action(description="Reject/deactivate selected student accounts")
def reject_students(modeladmin, request, queryset):
    queryset.filter(role="STUDENT").update(is_active=False)

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("email", "first_name", "last_name")
    actions = [approve_students, reject_students]
    fields = ("email", "password", "first_name", "last_name", "role",
              "is_active", "is_staff", "is_superuser", "groups", "user_permissions")
    readonly_fields = ("password",)

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("registration_number", "first_name", "last_name", "user", "cgpa", "education")
    search_fields = ("registration_number", "first_name", "user__email")
