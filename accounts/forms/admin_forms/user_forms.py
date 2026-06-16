from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from wafanyakazi.models import CustomUser, Staff

class UserCreateForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'user_type', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        self.fields['user_type'].widget.attrs.update({'class': 'form-control select2'})
        self.fields['is_active'].widget.attrs.update({'class': 'form-check-input'})

class UserEditForm(UserChangeForm):
    password = None  # remove password field from edit form
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'user_type', 'is_active']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        self.fields['user_type'].widget.attrs.update({'class': 'form-control select2'})
        self.fields['is_active'].widget.attrs.update({'class': 'form-check-input'})
