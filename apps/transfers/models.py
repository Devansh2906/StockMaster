from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
import uuid


class InternalTransfer(models.Model):
    """Internal Transfer Model - Move stock between locations"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('waiting', 'Waiting'),
        ('done', 'Done'),
        ('canceled', 'Canceled'),
    ]
    
    transfer_number = models.CharField(max_length=50, unique=True, editable=False)
    source_warehouse = models.ForeignKey('inventory.Warehouse', on_delete=models.CASCADE, related_name='transfers_out')
    source_location = models.ForeignKey('inventory.Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='transfers_from')
    destination_warehouse = models.ForeignKey('inventory.Warehouse', on_delete=models.CASCADE, related_name='transfers_in')
    destination_location = models.ForeignKey('inventory.Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='transfers_to')
    scheduled_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_transfers')
    created_at = models.DateTimeField(auto_now_add=True)
    validated_at = models.DateTimeField(null=True, blank=True)
    validated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='validated_transfers')
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Transfer {self.transfer_number}"
    
    def save(self, *args, **kwargs):
        if not self.transfer_number:
            self.transfer_number = f"TRF-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('transfers:detail', kwargs={'pk': self.pk})
    
    def get_total_quantity(self):
        """Get total quantity of all items"""
        return self.lines.aggregate(total=models.Sum('quantity'))['total'] or 0


class TransferLine(models.Model):
    """Transfer Line Item"""
    transfer = models.ForeignKey(InternalTransfer, on_delete=models.CASCADE, related_name='lines')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        ordering = ['id']
    
    def __str__(self):
        return f"{self.transfer.transfer_number} - {self.product.name} x {self.quantity}"
    
    def get_available_stock(self):
        """Get available stock at source location"""
        from apps.inventory.models import Stock
        try:
            stock = Stock.objects.get(
                product=self.product,
                warehouse=self.transfer.source_warehouse,
                location=self.transfer.source_location
            )
            return stock.quantity
        except Stock.DoesNotExist:
            return 0
