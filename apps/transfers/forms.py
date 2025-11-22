from django import forms
from .models import InternalTransfer, TransferLine
from apps.inventory.models import Warehouse, Location
from apps.products.models import Product


class TransferForm(forms.ModelForm):
    """Internal Transfer form"""
    
    class Meta:
        model = InternalTransfer
        fields = ['source_warehouse', 'source_location', 'destination_warehouse', 'destination_location', 'scheduled_date', 'notes', 'status']
        widgets = {
            'source_warehouse': forms.Select(attrs={'class': 'form-control'}),
            'source_location': forms.Select(attrs={'class': 'form-control'}),
            'destination_warehouse': forms.Select(attrs={'class': 'form-control'}),
            'destination_location': forms.Select(attrs={'class': 'form-control'}),
            'scheduled_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['source_warehouse'].queryset = Warehouse.objects.filter(is_active=True)
        self.fields['destination_warehouse'].queryset = Warehouse.objects.filter(is_active=True)
        self.fields['source_location'].queryset = Location.objects.filter(is_active=True)
        self.fields['destination_location'].queryset = Location.objects.filter(is_active=True)
        self.fields['source_location'].required = False
        self.fields['destination_location'].required = False
    
    def clean(self):
        cleaned_data = super().clean()
        source_warehouse = cleaned_data.get('source_warehouse')
        destination_warehouse = cleaned_data.get('destination_warehouse')
        
        if source_warehouse == destination_warehouse:
            raise forms.ValidationError('Source and destination warehouses must be different.')
        
        return cleaned_data


class TransferLineForm(forms.ModelForm):
    """Transfer line form"""
    
    class Meta:
        model = TransferLine
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)


TransferLineFormSet = forms.inlineformset_factory(
    InternalTransfer, TransferLine,
    form=TransferLineForm,
    extra=1,
    can_delete=True
)

