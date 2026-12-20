from django.urls import path
from . import views
urlpatterns = [
    path("apply/<int:pk>/", views.apply_job, name="apply_job"),
    path("resume/<int:pk>/", views.upload_resume, name="upload_resume"),
    path("my/", views.my_applications, name="my_applications"),
]
