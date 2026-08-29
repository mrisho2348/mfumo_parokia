from django import forms
from django.core.exceptions import ValidationError
from fedha.models import BudgetHead, CashCategory, CashbookEntry, FinancialYear
from django.utils import timezone


class BudgetHeadForm(forms.ModelForm):
    class Meta:
        model = BudgetHead
        # 'actual_amount' imeondolewa hapa kwa sababu sasa ni @property ya mfumo live
        fields = ['name', 'financial_year', 'planned_amount', 'remarks']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Salaries'}),
            'financial_year': forms.Select(attrs={'class': 'form-control select2-year'}),
            'planned_amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
        error_messages = {
            'name': {
                'required': 'Budget head name is required.', 
                # Ujumbe umeboreshwa ili uendane na ulinzi wa mwaka husika
                'unique': 'This budget head name already exists in the selected financial year.'
            },
            'financial_year': {'required': 'Please select a financial year.'},
            'planned_amount': {'required': 'Planned amount is required.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Kupanga miaka ya fedha kuanzia mpya zaidi ili kurahisisha uchaguzi
        self.fields['financial_year'].queryset = FinancialYear.objects.order_by('-start_date')
        self.fields['financial_year'].empty_label = "Select financial year..."

    def clean_name(self):
        """
        Inasafisha herufi za jina na kuondoa nafasi zilizo wazi (spaces).
        """
        name = self.cleaned_data.get('name', '').strip()
        return name

    def clean(self):
        """
        Uhakiki wa mtambuka (Cross-field validation):
        Inahakikisha jina la bajeti halijirudii ndani ya mwaka ule ule wa fedha.
        """
        cleaned_data = super().clean()
        name = cleaned_data.get('name')
        financial_year = cleaned_data.get('financial_year')

        # Uhakiki wa Kipekee: Majina yanaweza kufanana miaka tofauti (mfano: "Umeme" ya 2025 na "Umeme" ya 2026),
        # lakini ni marufuku kujirudia ndani ya Mwaka ule ule mmoja wa Fedha.
        if name and financial_year:
            duplicate_query = BudgetHead.objects.filter(
                name__iexact=name, 
                financial_year=financial_year
            )
            
            # Kama mhasibu anahariri (edit) bajeti iliyopo, isijikatae yenyewe
            if self.instance and self.instance.pk:
                duplicate_query = duplicate_query.exclude(pk=self.instance.pk)
                
            if duplicate_query.exists():
                self.add_error('name', f'A budget line named "{name}" already exists for {financial_year.name}.')

        return cleaned_data


class CashCategoryForm(forms.ModelForm):
    class Meta:
        model = CashCategory
        fields = ['name', 'category_type', 'default_budget_head', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mfano: Sadaka ya Kapu, Umeme, Gesi'}),
            'category_type': forms.Select(attrs={'class': 'form-control'}),
            'default_budget_head': forms.Select(attrs={'class': 'form-control select2-budget'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        error_messages = {
            'name': {
                'required': 'Jina la kundi la fedha linahitajika.',
                'unique': 'Kundi lenye jina hili tayari lipo kwenye mfumo.'
            },
            'category_type': {'required': 'Tafadhali chagua aina ya kundi (Mapato au Matumizi).'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Kuchuja Dropdown ionyeshe tu Fungu la Bajeti la mwaka wa fedha ulio hai (Active)
        try:
            active_fy = FinancialYear.objects.get(is_active=True)
            self.fields['default_budget_head'].queryset = BudgetHead.objects.filter(
                financial_year=active_fy
            ).order_by('name')
        except (FinancialYear.DoesNotExist, FinancialYear.MultipleObjectsReturned):
            self.fields['default_budget_head'].queryset = BudgetHead.objects.none()
            
        self.fields['default_budget_head'].empty_label = "Chagua Fungu la Bajeti..."
        self.fields['default_budget_head'].required = False  # Inaweza kuachwa wazi kama haina bajeti rasmi

    def clean_name(self):
        """Kusafisha jina na kuondoa nafasi zilizo wazi mwanzo na mwisho."""
        name = self.cleaned_data.get('name', '').strip()
        return name


class CashbookEntryForm(forms.ModelForm):
    class Meta:
        model = CashbookEntry
        fields = ['category', 'amount', 'date', 'description']
        widgets = {
            'category': forms.Select(attrs={'class': 'form-control select2-category'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01', 'placeholder': 'Kiasi cha TZS'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Maelezo mafupi ya muamala...'}),
        }
        error_messages = {
            'category': {'required': 'Tafadhali chagua kundi la fedha.'},
            'amount': {
                'required': 'Kiasi cha fedha kinahitajika.',
                'min_value': 'Kiasi lazima kiwe kikubwa kuliko sifuri.'
            },
            'date': {'required': 'Tarehe ya muamala inahitajika.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Onyesha makundi yote ya fedha yaliyowekwa hai (Active) kupangwa kwa jina
        self.fields['category'].queryset = CashCategory.objects.filter(is_active=True).order_by('category_type', 'name')
        self.fields['category'].empty_label = "Chagua kundi la muamala..."
        
        # Weka tarehe ya leo kiotomatiki kama ni muamala mpya
        if not self.instance.pk and not self.initial.get('date'):
            self.fields['date'].initial = timezone.now().date()

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise ValidationError('Kiasi cha fedha lazima kiwe kikubwa kuliko 0 TZS.')
        return amount

    def clean(self):
        cleaned_data = super().clean()
        entry_date = cleaned_data.get('date')

        if entry_date:
            # 1. Kuzuia makosa ya kuingiza tarehe ya mbele (Future Dates)
            if entry_date > timezone.now().date():
                self.add_error('date', 'Tarehe ya muamala haiwezi kuwa ya siku za mbeleni.')
                return cleaned_data

            # 2. Uhakiki wa Mwaka wa Fedha: Hakikisha tarehe ipo ndani ya mwaka ulio hai (Active FY)
            try:
                active_fy = FinancialYear.objects.get(is_active=True)
                if not (active_fy.start_date <= entry_date <= active_fy.end_date):
                    self.add_error(
                        'date', 
                        f'Tarehe iliyochaguliwa ipo nje ya Mwaka wa Fedha ulio hai "{active_fy.name}" '
                        f'({active_fy.start_date.strftime("%d/%m/%Y")} hadi {active_fy.end_date.strftime("%d/%m/%Y")}).'
                    )
            except FinancialYear.DoesNotExist:
                self.add_error('date', 'Mfumo hauna Mwaka wa Fedha uliowekwa hai (Active) kwa sasa.')
            except FinancialYear.MultipleObjectsReturned:
                self.add_error('date', 'Mfumo una miaka ya fedha zaidi ya mmoja iliyo hai kwa pamoja.')

        return cleaned_data    