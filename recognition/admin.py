from django.contrib import admin
from .models import Student, Attendance


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "student_id",
        "name",
        "created_at",
    )

    search_fields = (
        "student_id",
        "name",
    )

    list_filter = (
        "created_at",
    )

    ordering = (
        "name",
    )

    list_per_page = 20

    readonly_fields = (
        "created_at",
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "created_at",
    )

    search_fields = (
        "student__student_id",
        "student__name",
    )

    list_filter = (
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    date_hierarchy = "created_at"

    list_per_page = 25

    readonly_fields = (
        "created_at",
    )