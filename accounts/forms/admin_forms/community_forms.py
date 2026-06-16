from django import forms
from wanajumuiya.models import Community, Zone

class CommunityForm(forms.ModelForm):
    class Meta:
        model = Community
        fields = ['name', 'zone', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., St. Joseph Community'}),
            'zone': forms.Select(attrs={'class': 'form-control select2-zone'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional description'}),
        }
        error_messages = {
            'name': {'required': 'Community name is required.', 'unique': 'A community with this name already exists.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['zone'].queryset = Zone.objects.all().order_by('name')
        self.fields['zone'].empty_label = "Select zone..."