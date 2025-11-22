from django import forms
from .models import Delivery, DeliveryLine
from apps.inventory.models import Warehouse, Location
from apps.products.models import Product


class DeliveryForm(forms.ModelForm):
    """Delivery form"""
    
    class Meta:
        model = Delivery
        fields = ['customer', 'warehouse', 'location', 'delivery_date', 'notes', 'status']
        widgets = {
            'customer': forms.TextInput(attrs={'class': 'form-control'}),
            'warehouse': forms.Select(attrs={'class': 'form-control'}),
            'location': forms.Select(attrs={'class': 'form-control'}),
            'delivery_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['warehouse'].queryset = Warehouse.objects.filter(is_active=True)
        self.fields['location'].queryset = Location.objects.filter(is_active=True)
        self.fields['location'].required = False


class DeliveryLineForm(forms.ModelForm):
    """Delivery line form"""
    
    class Meta:
        model = DeliveryLine
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product'].queryset = Product.objects.filter(is_active=True)


DeliveryLineFormSet = forms.inlineformset_factory(
    Delivery, DeliveryLine,
    form=DeliveryLineForm,
    extra=1,
    can_delete=True
)

