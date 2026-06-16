from django import forms
from wanajumuiya.models import Zone

class ZoneForm(forms.ModelForm):
    class Meta:
        model = Zone
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
