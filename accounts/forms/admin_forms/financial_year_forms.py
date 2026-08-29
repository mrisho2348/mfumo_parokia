import re
from django import forms
from django.core.exceptions import ValidationError
from fedha.models import BaptismLevyRate, FinancialYear

class FinancialYearForm(forms.ModelForm):
    class Meta:
        model = FinancialYear
        fields = ['name', 'is_active', 'start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 2025/2026'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        error_messages = {
            'name': {
                'required': 'Financial year name is required.', 
                'unique': 'This year already exists.'
            },
            'start_date': {'required': 'Start date is required.'},
            'end_date': {'required': 'End date is required.'},
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        pattern = r'^(\d{4})/(\d{4})$'
        match = re.match(pattern, name)
        
        if not match:
            raise ValidationError('Invalid format. Name must be in the format YYYY/YYYY (e.g., 2025/2026).')
        
        start_yr, end_yr = int(match.group(1)), int(match.group(2))
        if end_yr != start_yr + 1:
            raise ValidationError(f'Invalid sequential years. Did you mean {start_yr}/{start_yr + 1}?')
            
        return name

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        is_active = cleaned_data.get('is_active')

        # 1. Date chronological validation
        if start_date and end_date and start_date >= end_date:
            self.add_error('end_date', 'End date must be after start date.')

        # ========================================================
        # 2. SINGLE ACTIVE FINANCIAL YEAR VALIDATION
        # ========================================================
        if is_active:
            # Query active years in the database
            active_years = FinancialYear.objects.filter(is_active=True)
            
            # If updating an existing record, exclude it from the check
            if self.instance and self.instance.pk:
                active_years = active_years.exclude(pk=self.instance.pk)
            
            if active_years.exists():
                already_active = active_years.first()
                self.add_error(
                    'is_active', 
                    f'Another financial year ("{already_active.name}") is already active. '
                    f'Deactivate it first before activating this one.'
                )

        return cleaned_data


class BaptismLevyRateForm(forms.ModelForm):
    class Meta:
        model = BaptismLevyRate
        fields = ['financial_year', 'community', 'amount_per_member']
 
    def clean(self):
        cleaned = super().clean()
        fy = cleaned.get('financial_year')
        community = cleaned.get('community')
        if fy and community:
            qs = BaptismLevyRate.objects.filter(financial_year=fy, community=community)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError(
                    f'Kiwango cha "{community.name}" kwa mwaka "{fy.name}" tayari kimewekwa. '
                    f'Hariri kilichopo badala ya kuongeza kingine.'
                )
        return cleaned
    