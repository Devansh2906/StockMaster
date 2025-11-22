from django import forms
from .models import StockAdjustment
from apps.inventory.models import Warehouse, Location
from apps.products.models import Product
from apps.inventory.models import Stock


class AdjustmentForm(forms.ModelForm):
    """Stock Adjustment form"""
    
    class Meta:
        model = StockAdjustment
        fields = ['product', 'warehouse', 'location', 'counted_quantity', 'reason', 'notes']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'warehouse': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.Select(attrs={'class': 'form-control'}),
            'counted_quantity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'reason': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)
        self.fields['warehouse'].queryset = Warehouse.objects.filter(is_active=True)
        self.fields['location'].queryset = Location.objects.filter(is_active=True)
        self.fields['location'].required = False
    
    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        warehouse = cleaned_data.get('warehouse')
        location = cleaned_data.get('location')
        counted_quantity = cleaned_data.get('counted_quantity')
        
        if product and warehouse and counted_quantity is not None:
            # Get recorded quantity
            try:
                stock = Stock.objects.get(
                    product=product,
                    warehouse=warehouse,
                    location=location
                )
                recorded = stock.quantity
            except Stock.DoesNotExist:
                recorded = 0
            
            cleaned_data['recorded_quantity'] = recorded
            cleaned_data['difference'] = counted_quantity - recorded
        
        return cleaned_data

