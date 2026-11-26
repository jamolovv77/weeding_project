from django.contrib import admin
from .models import Guest


@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'phone',
        'rsvp',
        'created_at',
        'responded_at'
    )

    search_fields = (
        'first_name',
        'last_name',
        'phone'
    )

    list_filter = ('rsvp',)