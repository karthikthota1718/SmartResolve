from django.db import models
from django.contrib.auth.models import User
import uuid
from django.core.mail import send_mail
from django.conf import settings


class Complaint(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
    ]

    complaint_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    priority = models.CharField(max_length=20)

    file = models.FileField(upload_to='complaints/', blank=True, null=True)

    # Location text (auto-generated from GPS if available)
    location = models.CharField(max_length=200, blank=True, null=True)

    # GPS fields
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    department = models.CharField(max_length=100, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        # Check if new object
        is_new = self.pk is None

        # Get old status before saving
        old_status = None

        if not is_new:
            old_status = Complaint.objects.filter(
                pk=self.pk
            ).values_list('status', flat=True).first()

        # Generate complaint tracking ID
        if not self.complaint_id:
            self.complaint_id = "CMP-" + str(uuid.uuid4().hex[:6]).upper()

        # Auto-create location from latitude & longitude
        if self.latitude is not None and self.longitude is not None:
            self.location = f"{self.latitude}, {self.longitude}"

        # Save complaint
        super().save(*args, **kwargs)

        # Send email only if status changed (not on creation)
        if not is_new and old_status != self.status and self.user.email:

            send_mail(
                subject="Complaint Status Updated",
                message=f"""
Dear {self.user.username},

Your complaint ({self.complaint_id}) status has been updated.

New Status: {self.status}

Thank you,
Smart Digital Complaint System
""",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[self.user.email],
                fail_silently=False,
            )

    def __str__(self):
        return self.complaint_id