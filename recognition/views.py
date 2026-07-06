from django.shortcuts import render, redirect
from django.contrib import messages
import subprocess
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def run_python_file(filename, *args):
    """
    Execute Python script with optional command-line arguments.
    """

    file_path = os.path.join(BASE_DIR, filename)

    try:

        command = [sys.executable, file_path]

        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            return True, result.stdout

        return False, result.stderr

    except Exception as e:
        return False, str(e)


def home(request):
    return render(request, "home.html")


def register_page(request):
    return render(request, "register.html")


def register_student(request):

    if request.method != "POST":
        return redirect("register_page")

    student_id = request.POST.get("student_id", "").strip()
    student_name = request.POST.get("name", "").strip()

    if not student_id or not student_name:

        messages.error(
            request,
            "Student ID and Name are required."
        )

        return redirect("register_page")

    success, output = run_python_file(
        "capture_faces.py",
        student_id,
        student_name
    )

    if success:
        messages.success(
            request,
            "Student registered successfully."
        )
    else:
        messages.error(request, output)

    return redirect("home")


def train_model(request):

    success, output = run_python_file(
        "train_model.py"
    )

    if success:
        messages.success(
            request,
            "Model trained successfully."
        )
    else:
        messages.error(request, output)

    return redirect("home")


def take_attendance(request):

    success, output = run_python_file(
        "recognize.py"
    )

    if success:
        messages.success(
            request,
            "Attendance completed."
        )
    else:
        messages.error(request, output)

    return redirect("home")


def attendance_records(request):

    attendance_file = os.path.join(
        BASE_DIR,
        "attendance",
        "attendance.csv"
    )

    records = []

    if os.path.exists(attendance_file):

        with open(attendance_file, "r") as file:

            next(file, None)

            for line in file:

                row = line.strip().split(",")

                if len(row) >= 4:

                    records.append({
                        "student": row[1],
                        "time": f"{row[2]} {row[3]}"
                    })

    context = {
        "records": records,
        "total_records": len(records)
    }

    return render(
        request,
        "attendance.html",
        context
    )