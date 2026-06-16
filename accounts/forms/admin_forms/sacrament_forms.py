from django import forms
from liturujia.models import Sacrament
from wanajumuiya.models import Member


class SacramentForm(forms.ModelForm):
    class Meta:
        model = Sacrament
        fields = [
            'member', 'sacrament_type', 'date', 'minister',
            'certificate_number', 'remarks'
        ]
        widgets = {
            'member': forms.Select(attrs={'class': 'form-control select2-member'}),
            'sacrament_type': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'minister': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Rev. Father John'}),
            'certificate_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., CERT-2024-001'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any additional remarks'}),
        }
        error_messages = {
            'member': {'required': 'Please select a member.'},
            'sacrament_type': {'required': 'Please select a sacrament type.'},
            'date': {'required': 'Date is required.'},
            'minister': {'required': 'Minister name is required.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order members by christian name for better UX
        self.fields['member'].queryset = Member.objects.select_related(
            'household__community__zone'
        ).order_by('christian_name', 'family_name')
        self.fields['member'].empty_label = "Select member..."
