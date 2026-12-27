from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
import re
from .models import Complaint


# ================= REGISTER FORM =================
class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter Password"
        })
    )

    class Meta:
        model = User
        fields = ["username", "email", "password"]

        widgets = {
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Username"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Email"
            }),
        }

    # ✅ STRICT USERNAME VALIDATION (no uppercase, no special chars, no starting number)
    def clean_username(self):
        username = self.cleaned_data.get("username")

        pattern = r'^[a-z][a-z0-9]*$'

        if not re.match(pattern, username):
            raise forms.ValidationError(
                "Use only lowercase letters and numbers. Must start with a letter (e.g., user123)."
            )

        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Username already exists. Please choose another.")

        return username

    def clean_email(self):
        return self.cleaned_data.get("email").lower()


# ================= LOGIN FORM =================
class LoginForm(AuthenticationForm):

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter Username"
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter Password"
        })
    )

    # ✅ SAME VALIDATION IN LOGIN
    def clean_username(self):
        username = self.cleaned_data.get("username")

        pattern = r'^[a-z][a-z0-9]*$'

        if not re.match(pattern, username):
            raise forms.ValidationError("Invalid username format")

        return username.lower()


# ================= COMPLAINT FORM =================
class ComplaintForm(forms.ModelForm):

    title = forms.CharField(
        help_text="Only letters and spaces allowed (no numbers or special characters).",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Complaint Title"
        })
    )

    description = forms.CharField(
        max_length=300,
        help_text="Maximum 300 characters allowed.",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "placeholder": "Write your complaint...",
            "rows": 5,
            "maxlength": "300"
        })
    )

    class Meta:
        model = Complaint
        fields = ["title", "description"]

    # ✅ TITLE VALIDATION (no numbers, no special chars)
    def clean_title(self):
        title = self.cleaned_data.get("title")

        pattern = r'^[a-zA-Z ]+$'

        if not re.match(pattern, title):
            raise forms.ValidationError(
                "Title should contain only letters and spaces."
            )

        return title


# ================= CONTACT FORM =================
class ContactForm(forms.Form):

    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Your Name"
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Your Email"
        })
    )

    subject = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Subject"
        })
    )

    message = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "placeholder": "Write your message...",
            "rows": 5
        })
    )

    def clean_email(self):
        return self.cleaned_data.get("email").lower()