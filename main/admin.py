from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'complaint_id',
        'user',
        'title',
        'category',
        'priority',
        'status',
        'department',
        'created_at'
    )

    list_filter = (
        'status',
        'category',
        'priority',
        'department'
    )

    search_fields = (
        'complaint_id',
        'title',
        'user__username'
    )

    ordering = ('-created_at',)