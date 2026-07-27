from django import forms
from users.models import User


class CitizenProfileForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "emergency_contact",
        ]

        widgets = {

            "first_name": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "last_name": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control"
            }),

            "phone_number": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "emergency_contact": forms.TextInput(attrs={
                "class": "form-control"
            }),

        }