from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            "student_id",
            "name",
        ]

        widgets = {

            "student_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Student ID",
                    "autocomplete": "off",
                }
            ),

            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Full Name",
                    "autocomplete": "off",
                }
            ),
        }

        labels = {
            "student_id": "Student ID",
            "name": "Student Name",
        }

        help_texts = {
            "student_id": "",
            "name": "",
        }

    def clean_student_id(self):
        student_id = self.cleaned_data["student_id"].strip()

        if len(student_id) < 2:
            raise forms.ValidationError(
                "Student ID must contain at least 2 characters."
            )

        return student_id

    def clean_name(self):
        name = self.cleaned_data["name"].strip().title()

        if len(name) < 3:
            raise forms.ValidationError(
                "Student name is too short."
            )

        return name