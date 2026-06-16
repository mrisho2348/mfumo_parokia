from django import forms
from django.utils import timezone
from wanajumuiya.models import Household, Community

class HouseholdForm(forms.ModelForm):
    class Meta:
        model = Household
        fields = ['head_of_household', 'phone', 'address', 'community', 'number_of_family_members', 'remarks', 'registration_date']
        widgets = {
            'head_of_household': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., John Doe'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 0712345678'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Physical address or location'}),
            'community': forms.Select(attrs={'class': 'form-control select2-community'}),
            'number_of_family_members': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Any additional notes'}),
            'registration_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        error_messages = {
            'head_of_household': {'required': 'Head of household name is required.'},
            'community': {'required': 'Community is required.'},
            'number_of_family_members': {'min_value': 'At least 1 family member.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['community'].queryset = Community.objects.select_related('zone').all().order_by('zone__name', 'name')
        self.fields['community'].empty_label = "Select community..."
        self.fields['registration_date'].widget.attrs['value'] = timezone.now().date().isoformat()