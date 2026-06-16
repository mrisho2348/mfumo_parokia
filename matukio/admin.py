from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'requires_security', 'police_letter_sent')
    list_filter = ('requires_security', 'date')