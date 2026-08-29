from django import forms
from django.utils import timezone
from django.core.exceptions import ValidationError
from fedha.models import Contribution, HouseholdPledge
from wanajumuiya.models import Household, Member


class BootstrapFormMixin:
    """Match the Bootstrap form-control treatment used by Admin modal forms."""
    def apply_bootstrap_classes(self):
        for field in self.fields.values():
            css_class = 'form-check-input' if isinstance(field.widget, forms.CheckboxInput) else 'form-control'
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{existing} {css_class}'.strip()


class ScopedHouseholdForm(forms.ModelForm):
    class Meta:
        model = Household
        fields = ('head_of_household', 'phone', 'address', 'number_of_family_members', 'remarks', 'registration_date')
        widgets = {'registration_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        BootstrapFormMixin.apply_bootstrap_classes(self)


class ScopedMemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = ('christian_name', 'family_name', 'gender', 'date_of_birth', 'phone',
                  'household', 'role_in_household', 'is_baptized', 'has_first_communion',
                  'is_confirmed', 'is_married', 'is_apostolate_member', 'notes', 'age')

    def __init__(self, *args, households, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['household'].queryset = households
        # Apply Bootstrap classes (as before)

    def clean(self):
        cleaned_data = super().clean()
        dob = cleaned_data.get('date_of_birth')
        age = cleaned_data.get('age')

        if not dob and not age:
            raise ValidationError('Tafadhali jaza tarehe ya kuzaliwa au umri.')

        if dob and age:
            raise ValidationError('Tafadhali jaza tarehe ya kuzaliwa AU umri, si zote mbili.')

        if age and not dob:
            current_year = timezone.now().year
            birth_year = current_year - age
            cleaned_data['date_of_birth'] = timezone.datetime(birth_year, 1, 1).date()

        if dob and not age:
            today = timezone.now().date()
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            cleaned_data['age'] = age

        return cleaned_data

# community_leader_forms.py

from accounts.forms.admin_forms.contribution_forms import ContributionForm

class ScopedContributionForm(ContributionForm):
    def __init__(self, *args, members, **kwargs):
        super().__init__(*args, **kwargs)
        # Override the member queryset to only show members of the leader's communities
        self.fields['member'].queryset = members
        # The parent class already sets budget_head queryset and includes clean() logic.


class HouseholdPledgeForm(forms.ModelForm):
    class Meta:
        model = HouseholdPledge
        fields = ('household', 'financial_year', 'pledge_type', 'pledged_amount', 'notes')

    def __init__(self, *args, households, **kwargs):
        super().__init__(*args, **kwargs)
        BootstrapFormMixin.apply_bootstrap_classes(self)
        self.fields['household'].queryset = households
