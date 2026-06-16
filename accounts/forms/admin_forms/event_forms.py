from django import forms
from matukio.models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            'name', 'date', 'start_time', 'end_time', 'location',
            'description', 'requires_security', 'police_letter_sent', 'police_response'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Pentecost Vigil'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Church Hall'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'requires_security': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'police_letter_sent': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'police_response': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        error_messages = {
            'name': {'required': 'Event name is required.'},
            'date': {'required': 'Event date is required.'},
            'start_time': {'required': 'Start time is required.'},
            'end_time': {'required': 'End time is required.'},
            'description': {'required': 'Description is required.'},
        }

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        if start_time and end_time and start_time >= end_time:
            raise forms.ValidationError("End time must be after start time.")
        return cleaned_data