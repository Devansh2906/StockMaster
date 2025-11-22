from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
import uuid


class Delivery(models.Model):
    """Delivery Order Model - Outgoing Stock"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('picking', 'Picking'),
        ('ready', 'Ready'),
        ('done', 'Done'),
        ('canceled', 'Canceled'),
    ]
    
    delivery_number = models.CharField(max_length=50, unique=True, editable=False)
    customer = models.CharField(max_length=255)
    warehouse = models.ForeignKey('inventory.Warehouse', on_delete=models.CASCADE, related_name='deliveries')
    location = models.ForeignKey('inventory.Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries')
    delivery_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_deliveries')
    created_at = models.DateTimeField(auto_now_add=True)
    validated_at = models.DateTimeField(null=True, blank=True)
    validated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='validated_deliveries')
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Deliveries'
    
    def __str__(self):
        return f"Delivery {self.delivery_number} - {self.customer}"
    
    def save(self, *args, **kwargs):
        if not self.delivery_number:
            self.delivery_number = f"DEL-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('deliveries:detail', kwargs={'pk': self.pk})
    
    def get_total_quantity(self):
        """Get total quantity of all items"""
        return self.lines.aggregate(total=models.Sum('quantity'))['total'] or 0


class DeliveryLine(models.Model):
    """Delivery Line Item"""
    delivery = models.ForeignKey(Delivery, on_delete=models.CASCADE, related_name='lines')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        ordering = ['id']
    
    def __str__(self):
        return f"{self.delivery.delivery_number} - {self.product.name} x {self.quantity}"
    
    def get_available_stock(self):
        """Get available stock for this product at delivery warehouse/location"""
        from apps.inventory.models import Stock
        try:
            stock = Stock.objects.get(
                product=self.product,
                warehouse=self.delivery.warehouse,
                location=self.delivery.location
            )
            return stock.quantity
        except Stock.DoesNotExist:
            return 0
