from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class CustomUserCreationForm(UserCreationForm):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your username",
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your email",
        })
    )

    phone_number = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "08012345678",
        })
    )

    emergency_contact = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Emergency contact number",
        })
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Create password",
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Confirm password",
        })
    )

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "phone_number",
            "emergency_contact",
        )

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "A user with this email already exists."
            )

        return email

# from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from .models import User


# class CustomUserCreationForm(UserCreationForm):
#     class Meta:
#         model = User
#         fields = (
#             'username',
#             'email',
#             'phone_number',
#             'emergency_contact',
#         )

#     def clean_email(self):
#         email = self.cleaned_data.get('email')

#         if User.objects.filter(email=email).exists():
#             raise forms.ValidationError(
#                 "A user with this email already exists."
#             )

#         return email