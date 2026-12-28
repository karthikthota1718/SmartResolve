from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from django.contrib.auth.views import redirect_to_login

from .models import Complaint
from .forms import RegisterForm, LoginForm, ContactForm


# =========================
# Home Page
# =========================
@never_cache
def home(request):
    return render(request, "home.html")


# =========================
# Register Page
# =========================
@never_cache
def register_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    form = RegisterForm(request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            user = form.save(commit=False)

            user.username = user.username.lower()
            user.email = user.email.lower()

            user.set_password(form.cleaned_data["password"])
            user.save()

            messages.success(
                request,
                "Account created successfully! Please login."
            )

            return redirect("login")

        else:
            messages.error(
                request,
                "Please correct the errors below."
            )

    return render(request, "register.html", {"form": form})


# =========================
# Login Page
# =========================
@never_cache
def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    form = LoginForm(request, data=request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(request, "Login successful!")

            return redirect("home")

        else:
            messages.error(
                request,
                "Invalid username or password"
            )

    return render(request, "login.html", {"form": form})


# =========================
# Logout
# =========================
@never_cache
@require_POST
def logout_view(request):

    logout(request)

    request.session.flush()

    messages.info(request, "Logged out successfully.")

    return redirect("login")


# =========================
# Choose Complaint Type
# =========================
@login_required
@never_cache
def choose_complaint_type(request):

    return render(request, "category_selection.html")


# =========================
# Submit Complaint
# =========================
@login_required
@never_cache
def submit_complaint(request):

    selected_category = request.GET.get("category", "")

    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")
        category = request.POST.get("category")
        priority = request.POST.get("priority")

        # GPS handling
        lat = request.POST.get("latitude")
        lon = request.POST.get("longitude")

        try:
            latitude = float(lat) if lat else None
            longitude = float(lon) if lon else None

        except (ValueError, TypeError):
            latitude = None
            longitude = None

        # Location
        if latitude is not None and longitude is not None:

            location = f"{latitude}, {longitude}"

        else:

            location = (
                request.POST.get("location")
                or "Location Not Provided"
            )

        # Create complaint
        complaint = Complaint.objects.create(
            user=request.user,
            title=title,
            description=description,
            category=category,
            priority=priority,
            location=location,
            latitude=latitude,
            longitude=longitude,
            file=request.FILES.get("file")
        )

        # Email confirmation
        if request.user.email:

            send_mail(
                subject="Complaint Submitted Successfully",

                message=f"""
Dear {request.user.username},

Your complaint has been submitted successfully.

Tracking ID: {complaint.complaint_id}
Status: {complaint.status}

Thank you,
Smart Digital Complaint System
""",

                from_email=settings.EMAIL_HOST_USER,

                recipient_list=[request.user.email],

                fail_silently=True,
            )

        messages.success(
            request,
            "Complaint submitted successfully!"
        )

        # POST → REDIRECT → GET
        return redirect(
            "success",
            complaint_id=complaint.complaint_id
        )

    return render(
        request,
        "submit_complaint.html",
        {
            "selected_category": selected_category
        }
    )


# =========================
# Success Page
# =========================
@login_required
@never_cache
def success_view(request, complaint_id):

    complaint = get_object_or_404(
        Complaint,
        complaint_id=complaint_id,
        user=request.user
    )

    return render(
        request,
        "success.html",
        {
            "complaint": complaint
        }
    )


# =========================
# Track Complaint
# =========================
@never_cache
def track_complaint(request):

    complaint = None

    cid = request.GET.get("complaint_id")

    if cid:

        complaint = Complaint.objects.filter(
            complaint_id=cid
        ).first()

        if not complaint:

            messages.error(
                request,
                "Invalid Complaint ID"
            )

    return render(
        request,
        "track.html",
        {
            "complaint": complaint
        }
    )


# =========================
# Contact Page
# =========================
@never_cache
def contact_view(request):

    form = ContactForm(request.POST or None)

    success = False

    if request.method == "POST":

        if form.is_valid():

            full_message = f"""
New Customer Support Message

Name: {form.cleaned_data['name']}
Email: {form.cleaned_data['email']}
Subject: {form.cleaned_data['subject']}

Message:
{form.cleaned_data['message']}
"""

            send_mail(
                subject=f"Customer Care: {form.cleaned_data['subject']}",

                message=full_message,

                from_email=settings.EMAIL_HOST_USER,

                recipient_list=[settings.EMAIL_HOST_USER],

                fail_silently=True,
            )

            success = True

            messages.success(
                request,
                "Message sent successfully!"
            )

            form = ContactForm()

    return render(
        request,
        "contact.html",
        {
            "form": form,
            "success": success
        }
    )