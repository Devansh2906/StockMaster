from django import forms
from .models import Receipt, ReceiptLine
from apps.inventory.models import Warehouse, Location
from apps.products.models import Product


class ReceiptForm(forms.ModelForm):
    """Receipt form"""
    
    class Meta:
        model = Receipt
        fields = ['supplier', 'warehouse', 'location', 'expected_date', 'notes', 'status']
        widgets = {
            'supplier': forms.TextInput(attrs={'class': 'form-control'}),
            'warehouse': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.Select(attrs={'class': 'form-control'}),
            'expected_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['warehouse'].queryset = Warehouse.objects.filter(is_active=True)
        self.fields['location'].queryset = Location.objects.filter(is_active=True)
        self.fields['location'].required = False


class ReceiptLineForm(forms.ModelForm):
    """Receipt line form"""
    
    class Meta:
        model = ReceiptLine
        fields = ['product', 'quantity', 'unit_price']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'unit_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)
        self.fields['unit_price'].required = False


ReceiptLineFormSet = forms.inlineformset_factory(
    Receipt, ReceiptLine,
    form=ReceiptLineForm,
    extra=1,
    can_delete=True
)

