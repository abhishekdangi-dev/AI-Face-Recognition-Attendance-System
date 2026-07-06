from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Student Registration
    path("register/", views.register_page, name="register_page"),
    path("register/save/", views.register_student, name="register_student"),

    # AI Training
    path("train/", views.train_model, name="train"),

    # Attendance
    path("attendance/", views.take_attendance, name="attendance"),

    # Records
    path("records/", views.attendance_records, name="records"),
]