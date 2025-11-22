from django import forms
from .models import Product, Category


class ProductForm(forms.ModelForm):
    """Product form"""
    
    class Meta:
        model = Product
        fields = ['name', 'sku', 'category', 'unit_of_measure', 'description', 'image', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Product Name'}),
            'sku': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'SKU/Product Code'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'unit_of_measure': forms.Select(attrs={'class': 'form-control'}, choices=[
                ('pcs', 'Pieces'),
                ('kg', 'Kilograms'),
                ('g', 'Grams'),
                ('l', 'Liters'),
                ('ml', 'Milliliters'),
                ('m', 'Meters'),
                ('cm', 'Centimeters'),
            ]),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Product description'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()
        self.fields['category'].empty_label = 'Select Category (optional)'

