from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_student, name='register'),
    path('train/', views.train_model, name='train'),
    path('attendance/', views.take_attendance, name='attendance'),
    path('records/', views.attendance_records, name='records'),
]
