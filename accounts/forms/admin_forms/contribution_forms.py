# ============================================================
# NYONGEZA: Uthibitisho wa "Ada ya Ubatizo" - muumini ANAYELIPA
# lazima awe ameshabatizwa. Hii inaenda ndani ya ContributionForm.clean()
# (accounts/forms/admin_forms/contribution_forms.py) - HAIHITAJIKI
# kuandikwa tena kwenye ScopedContributionForm ya community leader
# kwa sababu inarithi (inherits) moja kwa moja kutoka humu.
# ============================================================

from django import forms
from django.utils import timezone
from django.core.exceptions import ValidationError
from fedha.models import CashCategory, Contribution, FinancialYear, BudgetHead
from wanajumuiya.models import Member


class MemberChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        household = getattr(obj, 'household', None)
        community = getattr(household, 'community', None) if household else None
        community_name = community.name if community else "No Community"
        christian_name = getattr(obj, 'christian_name', '')
        family_name = getattr(obj, 'family_name', '')
        return f"{christian_name} {family_name} ({community_name})".strip()


class ContributionForm(forms.ModelForm):
    member = MemberChoiceField(
        queryset=Member.objects.none(),
        widget=forms.Select(attrs={'class': 'form-control select2-member'}),
        error_messages={'required': 'Please select a member.'}
    )

    class Meta:
        model = Contribution
        fields = ['member', 'contribution_type', 'budget_head', 'amount', 'date', 'remarks']
        widgets = {
            'contribution_type': forms.Select(attrs={'class': 'form-control'}),
            'budget_head': forms.Select(attrs={'class': 'form-control select2-budget'}),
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

        self.fields['member'].queryset = Member.objects.select_related(
            'household__community__zone'
        ).order_by('christian_name', 'family_name')
        self.fields['member'].empty_label = "Select member..."

        try:
            active_fy = FinancialYear.objects.get(is_active=True)
            self.fields['budget_head'].queryset = BudgetHead.objects.filter(financial_year=active_fy).order_by('name')
        except (FinancialYear.DoesNotExist, FinancialYear.MultipleObjectsReturned):
            self.fields['budget_head'].queryset = BudgetHead.objects.none()

        self.fields['budget_head'].empty_label = "Select budget line (Optional)..."
        self.fields['budget_head'].required = False

        if not self.instance.pk and not self.initial.get('date'):
            self.fields['date'].initial = timezone.now().date()

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise ValidationError('Contribution amount must be greater than 0 TZS.')
        return amount

    def clean(self):
        """
        Cross-field business validations:
        0. Ada ya Ubatizo (Baptism Levy) - muumini anayelipa lazima awe
           ameshabatizwa; muumini asiyebatizwa haruhusiwi kulipa ada hii.
        1. Confirms the transaction date does not lie in the future.
        2. Validates that the transaction drops cleanly inside the open active Financial Year window.
        3. Smart Mapping: Links contribution directly to a matching BudgetHead if left empty.
        """
        cleaned_data = super().clean()
        member = cleaned_data.get('member')
        contribution_date = cleaned_data.get('date')
        contribution_type = cleaned_data.get('contribution_type')
        budget_head = cleaned_data.get('budget_head')

        # 0. Baptism Levy Eligibility Rule (haitegemei tarehe - inachekiwa kwanza)
        if contribution_type == 'ADA_YA_UBATIZO' and member is not None:
            if not getattr(member, 'is_baptized', False):
                member_name = f"{getattr(member, 'christian_name', '')} {getattr(member, 'family_name', '')}".strip()
                self.add_error(
                    'contribution_type',
                    f'{member_name or "Muumini huyu"} bado hajabatizwa - Ada ya Ubatizo '
                    f'haiwezi kulipwa kwa muumini asiyebatizwa. Sahihisha rekodi ya '
                    f'ubatizo wake kwanza (Sacraments) kabla ya kuendelea.'
                )
                # Hatuachi 'return' hapa - tunaruhusu makosa mengine (tarehe, n.k.)
                # yaonekane pia kwa mpigo mmoja, badala ya kumlazimu mtumiaji
                # kurudia-rudia kutuma fomu kwa kila kosa moja moja.

        if contribution_date:
            # 1. Timeline Rule: Block future entry mistakes
            if contribution_date > timezone.now().date():
                self.add_error('date', 'Contribution date cannot be set in the future.')
                return cleaned_data

            # 2. Fiscal Alignment Rule: Find the designated open active financial year record
            try:
                active_fy = FinancialYear.objects.get(is_active=True)

                if not (active_fy.start_date <= contribution_date <= active_fy.end_date):
                    self.add_error(
                        'date',
                        f'The selected date falls outside the currently active financial year "{active_fy.name}" '
                        f'({active_fy.start_date.strftime("%d/%m/%Y")} to {active_fy.end_date.strftime("%d/%m/%Y")}).'
                    )
                    return cleaned_data

                # 3. Smart Budget Mapping Logic
                if not budget_head and contribution_type and active_fy:
                    lookup_keywords = {
                        'ZAKA': 'Zaka',
                        'MAVUNO': 'Mavuno',
                        'SADAKA': 'Sadaka',
                        'SADAKA_10': 'Zaka',
                        'ZAKA_SPECIAL': 'Zaka',
                        'ADA_YA_UBATIZO': 'Ubatizo',
                    }

                    keyword = lookup_keywords.get(contribution_type, '')
                    matched_head = BudgetHead.objects.filter(
                        financial_year=active_fy,
                        name__icontains=keyword
                    ).first()

                    if matched_head:
                        cleaned_data['budget_head'] = matched_head

            except FinancialYear.DoesNotExist:
                self.add_error(
                    'date',
                    'System Configuration Error: No active financial year is set up yet.'
                )
            except FinancialYear.MultipleObjectsReturned:
                self.add_error(
                    'date',
                    'System Integrity Error: Multiple financial years are marked active simultaneously.'
                )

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
        try:
            active_fy = FinancialYear.objects.get(is_active=True)
            self.fields['default_budget_head'].queryset = BudgetHead.objects.filter(
                financial_year=active_fy
            ).order_by('name')
        except (FinancialYear.DoesNotExist, FinancialYear.MultipleObjectsReturned):
            self.fields['default_budget_head'].queryset = BudgetHead.objects.none()

        self.fields['default_budget_head'].empty_label = "Chagua Fungu la Bajeti..."
        self.fields['default_budget_head'].required = False

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        return name


# ============================================================
# HIARI - ULINZI WA ZIADA (defense-in-depth) KATIKA MODEL:
# Kama kuna njia yoyote ya kuunda Contribution BILA kupitia
# ContributionForm (mfano: script ya uhamishaji data, Django
# admin ya moja kwa moja, au API ya baadaye), ongeza hii kwenye
# Contribution.save() kwenye fedha/models.py, KABLA ya sehemu
# ya receipt_number:
# ============================================================
#
# def save(self, *args, **kwargs):
#     if self.contribution_type == 'ADA_YA_UBATIZO' and self.member_id:
#         if not self.member.is_baptized:
#             raise ValidationError(
#                 f"{self.member.christian_name} {self.member.family_name} "
#                 "bado hajabatizwa - Ada ya Ubatizo haiwezi kulipwa."
#             )
#     ... (receipt_number logic iliyopo tayari) ...
#     super().save(*args, **kwargs)