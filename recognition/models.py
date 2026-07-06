from django.db import models


class Student(models.Model):
    student_id = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Student ID"
    )
    name = models.CharField(
        max_length=100,
        verbose_name="Full Name"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['name']
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.student_id} - {self.name}"


class Attendance(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendance_records"
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Attendance"
        verbose_name_plural = "Attendance Records"

    def __str__(self):
        return f"{self.student.name} | {self.created_at.strftime('%d-%m-%Y %I:%M %p')}"