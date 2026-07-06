from django.shortcuts import render
import subprocess
import os

def home(request):
    return render(request, 'home.html')


def register_student(request):
    subprocess.run(["python", "recognition/capture_faces.py"])
    return render(request, "home.html")


def train_model(request):
    subprocess.run(["python", "recognition/train_model.py"])
    return render(request, "home.html")


def take_attendance(request):
    subprocess.run(["python", "recognition/recognize.py"])
    return render(request, "home.html")


def attendance_records(request):
    file_path = "recognition/attendance/attendance.csv"

    data = []

    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            for line in f:
                data.append(line.strip().split(","))

    return render(request, "attendance.html", {"data": data})
