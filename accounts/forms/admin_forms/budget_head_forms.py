from django import forms
from django.core.exceptions import ValidationError
from fedha.models import BudgetHead, FinancialYear

class BudgetHeadForm(forms.ModelForm):
    class Meta:
        model = BudgetHead
        fields = ['name', 'financial_year', 'planned_amount', 'actual_amount', 'remarks']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Salaries'}),
            'financial_year': forms.Select(attrs={'class': 'form-control select2-year'}),
            'planned_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'actual_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        error_messages = {
            'name': {
                'required': 'Budget head name is required.', 
                'unique': 'This budget head name already exists across your system.'
            },
            'financial_year': {'required': 'Please select a financial year.'},
            'planned_amount': {'required': 'Planned amount is required.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order by newest start date first to make selection easy for users
        self.fields['financial_year'].queryset = FinancialYear.objects.order_by('-start_date')
        self.fields['financial_year'].empty_label = "Select financial year..."

    def clean_name(self):
        """
        Cleans the name field and checks for unique constraints 
        scoped only within the selected financial year.
        """
        name = self.cleaned_data.get('name', '').strip()
        return name

    def clean(self):
        """
        Cross-field validations:
        1. Ensures names are unique within the same financial year.
        2. Ensures actual expenditure does not blindly exceed planned limits.
        """
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        financial_year = cleaned_data.get('financial_year')
        planned_amount = cleaned_data.get('planned_amount')
        actual_amount = cleaned_data.get('actual_amount')

        # 1. Scoped Unique Validation: Budget names can repeat across years, 
        # but must be completely unique inside the SAME financial year.
        if name and financial_year:
            duplicate_query = BudgetHead.objects.filter(
                name__iexact=name, 
                financial_year=financial_year
            )
            
            # If editing an existing instance, exclude it from self-matching
            if self.instance and self.instance.pk:
                duplicate_query = duplicate_query.exclude(pk=self.instance.pk)
                
            if duplicate_query.exists():
                self.add_error('name', f'A budget line named "{name}" already exists for {financial_year.name}.')

        # 2. Financial Safeguard Validation: 
        if planned_amount is not None and actual_amount is not None:
            if actual_amount > planned_amount:
                self.add_error(
                    'actual_amount', 
                    f'Actual spent amount (TZS {actual_amount:,.2f}) cannot exceed '
                    f'the planned allocation (TZS {planned_amount:,.2f}).'
                )

        return cleaned_data