from django import forms
from django.utils import timezone
from django.core.exceptions import ValidationError
from fedha.models import Contribution, FinancialYear, Member

class MemberChoiceField(forms.ModelChoiceField):
    """
    Custom choice field to render descriptive labels in the select dropdown,
    displaying the member's name along with their specific Jumuiya (Community).
    """
    def label_from_instance(self, obj):
        community_name = obj.household.community.name if obj.household and obj.household.community else "No Community"
        return f"{obj.christian_name} {obj.family_name} ({community_name})"


class ContributionForm(forms.ModelForm):
    # Override member to use our descriptive dropdown display logic
    member = MemberChoiceField(
        queryset=Member.objects.none(),
        widget=forms.Select(attrs={'class': 'form-control select2-member'}),
        error_messages={'required': 'Please select a member.'}
    )

    class Meta:
        model = Contribution
        fields = ['member', 'contribution_type', 'amount', 'date', 'remarks']
        widgets = {
            'contribution_type': forms.Select(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        error_messages = {
            'contribution_type': {'required': 'Please select a contribution type.'},
            'amount': {
                'required': 'Amount is required.',
                'min_value': 'Amount must be greater than zero.'
            },
            'date': {'required': 'Date is required.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Optimize queries using select_related to prevent N+1 queries during rendering
        self.fields['member'].queryset = Member.objects.select_related(
            'household__community__zone'
        ).order_by('christian_name', 'family_name')
        self.fields['member'].empty_label = "Select member..."
        
        # Set default date fallback safely if it's a fresh creation form
        if not self.instance.pk and not self.initial.get('date'):
            self.fields['date'].initial = timezone.now().date()

    def clean_amount(self):
        """
        Validates that the logged transaction contains a positive non-zero balance.
        """
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise ValidationError('Contribution amount must be greater than 0 TZS.')
        return amount

    def clean(self):
        """
        Cross-field business validations:
        1. Confirms the transaction date does not lie in the future.
        2. Validates that the transaction drops cleanly inside the open active Financial Year window.
        """
        cleaned_data = super().clean()
        contribution_date = cleaned_data.get('date')

        if contribution_date:
            # 1. Timeline Rule: Block future entry mistakes
            if contribution_date > timezone.now().date():
                self.add_error('date', 'Contribution date cannot be set in the future.')
                return cleaned_data

            # 2. Fiscal Alignment Rule: Find the designated open active financial year record
            try:
                active_fy = FinancialYear.objects.get(is_active=True)
                
                # Check if the chosen contribution date resides safely within boundaries
                if not (active_fy.start_date <= contribution_date <= active_fy.end_date):
                    self.add_error(
                        'date', 
                        f'The selected date falls outside the currently active financial year "{active_fy.name}" '
                        f'({active_fy.start_date.strftime("%d/%m/%Y")} to {active_fy.end_date.strftime("%d/%m/%Y")}).'
                    )
            except FinancialYear.DoesNotExist:
                # Fallback if an administrative worker forgot to declare any active financial year
                self.add_error(
                    'date', 
                    'System Configuration Error: No active financial year is set up yet. '
                    'An administrator must activate a financial year before transactions can be logged.'
                )
            except FinancialYear.MultipleObjectsReturned:
                self.add_error(
                    'date',
                    'System Integrity Error: Multiple financial years are marked active simultaneously. '
                    'Please fix this configuration inside your database.'
                )

        return cleaned_data