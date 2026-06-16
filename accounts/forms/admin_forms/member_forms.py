from django import forms
from django.utils import timezone
from wanajumuiya.models import Member, Household

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = [
            'christian_name', 'family_name', 'gender', 'date_of_birth', 'phone',
            'household', 'role_in_household',
            'is_baptized', 'has_first_communion', 'is_confirmed', 'is_married',
            'is_apostolate_member', 'notes'
        ]
        widgets = {
            'christian_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., John'}),
            'family_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Doe'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 0712345678'}),
            'household': forms.Select(attrs={'class': 'form-control select2-household'}),
            'role_in_household': forms.Select(attrs={'class': 'form-control'}),
            'is_baptized': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'has_first_communion': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_confirmed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_married': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_apostolate_member': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Any additional notes'}),
        }
        error_messages = {
            'christian_name': {'required': 'Christian name is required.'},
            'gender': {'required': 'Please select gender.'},
            'household': {'required': 'Please select a household.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order households by head name for better UX
        self.fields['household'].queryset = Household.objects.select_related('community__zone').order_by('head_of_household')
        self.fields['household'].empty_label = "Select household..."
        # Set default role to CHILD if not set
        if not self.instance.pk and not self.initial.get('role_in_household'):
            self.fields['role_in_household'].initial = 'CHILD'