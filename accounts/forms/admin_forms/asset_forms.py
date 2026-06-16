from django import forms
from mali.models import AssetCategory, AssetItem


class AssetCategoryForm(forms.ModelForm):
    class Meta:
        model = AssetCategory
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Church Building'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional description of this category'}),
        }
        error_messages = {
            'name': {'required': 'Category name is required.', 'unique': 'This category name already exists.'},
        }


class AssetItemForm(forms.ModelForm):
    class Meta:
        model = AssetItem
        fields = ['name', 'category', 'quantity', 'condition', 'location', 'remarks']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Wooden Bench'}),
            'category': forms.Select(attrs={'class': 'form-control select2-category'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'placeholder': '1'}),
            'condition': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Main Church Hall'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any additional notes or observations'}),
        }
        error_messages = {
            'name': {'required': 'Item name is required.'},
            'category': {'required': 'Please select a category.'},
            'quantity': {'required': 'Quantity is required.', 'invalid': 'Quantity must be a valid number.'},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order categories by name for better UX
        self.fields['category'].queryset = AssetCategory.objects.order_by('name')
        self.fields['category'].empty_label = "Select category..."
