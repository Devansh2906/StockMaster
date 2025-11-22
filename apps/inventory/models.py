from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Warehouse(models.Model):
    """Warehouse Model"""
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)
    address = models.TextField(blank=True)
    contact_person = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Location(models.Model):
    """Location/Rack within Warehouse"""
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='locations')
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('warehouse', 'code')
        ordering = ['warehouse', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.warehouse.name})"


class Stock(models.Model):
    """Current Stock Levels Model"""
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='stocks')
    location = models.ForeignKey('Location', on_delete=models.CASCADE, related_name='stocks', null=True, blank=True)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stocks')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('product', 'warehouse', 'location')
        ordering = ['product__name']
    
    def __str__(self):
        loc_str = f" - {self.location.name}" if self.location else ""
        return f"{self.product.name} - {self.warehouse.name}{loc_str}: {self.quantity}"
    
    def is_low_stock(self):
        """Check if stock is low (below 10 units)"""
        return 0 < self.quantity < 10
    
    def is_out_of_stock(self):
        """Check if stock is zero"""
        return self.quantity <= 0


class StockMove(models.Model):
    """Stock Movement Ledger - All movements"""
    MOVE_TYPE_CHOICES = [
        ('receipt', 'Receipt'),
        ('delivery', 'Delivery'),
        ('transfer_in', 'Transfer In'),
        ('transfer_out', 'Transfer Out'),
        ('adjustment', 'Adjustment'),
    ]
    
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='moves')
    from_location = models.ForeignKey('Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='moves_out')
    to_location = models.ForeignKey('Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='moves_in')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='moves')
    move_type = models.CharField(max_length=20, choices=MOVE_TYPE_CHOICES)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text='Positive for increase, negative for decrease')
    reference = models.CharField(max_length=100, help_text='Document number (Receipt/Delivery/Transfer/Adjustment)')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.move_type} - {self.product.name} ({self.quantity})"

