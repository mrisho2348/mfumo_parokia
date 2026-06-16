from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from wafanyakazi.models import CustomUser, Staff


class UserAccountForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Leave blank to generate random'}),
        required=False,
        help_text="If left blank, an unusable placeholder password will be assigned initially."
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'user_type', 'is_active']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., john_doe'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'user_type': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        error_messages = {
            'username': {
                'required': 'Username is required.',
                'unique': 'A user with this username already exists.'
            },
            'email': {'required': 'Email is required.'}
        }

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if not email:
            raise ValidationError('An active email account is required.')
        
        # Ensure email uniqueness across custom users
        queryset = CustomUser.objects.filter(email__iexact=email)
        if self.instance and self.instance.pk:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise ValidationError('This email address is already in use by another user account.')
        return email


class StaffProfileForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['middle_name', 'position', 'start_date', 'salary', 'phone', 'contract_file', 'notes']
        widgets = {
            'middle_name': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.Select(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'contract_file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

    def clean_salary(self):
        salary = self.cleaned_data.get('salary')
        if salary is not None and salary < 0:
            raise ValidationError('Salary allocation cannot be a negative value.')
        return salary