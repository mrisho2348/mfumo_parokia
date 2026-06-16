from django.db import models

class Event(models.Model):
    name = models.CharField(max_length=200, verbose_name="Event Name")
    date = models.DateField(verbose_name="Date")
    start_time = models.TimeField(verbose_name="Start Time")
    end_time = models.TimeField(verbose_name="End Time")
    location = models.CharField(max_length=200, blank=True, verbose_name="Location")
    description = models.TextField(verbose_name="Event Description")
    requires_security = models.BooleanField(default=False, verbose_name="Requires Police Security?")
    police_letter_sent = models.BooleanField(default=False, verbose_name="Police Letter Sent?")
    police_response = models.TextField(blank=True, verbose_name="Police Response")
    request_date = models.DateField(auto_now_add=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.date}"

    class Meta:
        verbose_name = "Event"
        verbose_name_plural = "Events"