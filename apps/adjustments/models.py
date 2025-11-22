from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
import uuid


class StockAdjustment(models.Model):
    """Stock Adjustment Model - Physical count corrections"""
    REASON_CHOICES = [
        ('damaged', 'Damaged'),
        ('theft', 'Theft'),
        ('recount', 'Physical Recount'),
        ('expired', 'Expired'),
        ('other', 'Other'),
    ]
    
    adjustment_number = models.CharField(max_length=50, unique=True, editable=False)
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    warehouse = models.ForeignKey('inventory.Warehouse', on_delete=models.CASCADE)
    location = models.ForeignKey('inventory.Location', on_delete=models.SET_NULL, null=True, blank=True)
    recorded_quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text='System recorded quantity')
    counted_quantity = models.DecimalField(max_digits=10, decimal_places=2, help_text='Physically counted quantity')
    difference = models.DecimalField(max_digits=10, decimal_places=2, help_text='Counted - Recorded')
    reason = models.CharField(max_length=20, choices=REASON_CHOICES)
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_adjustments')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Adjustment {self.adjustment_number} - {self.product.name}"
    
    def save(self, *args, **kwargs):
        if not self.adjustment_number:
            self.adjustment_number = f"ADJ-{uuid.uuid4().hex[:8].upper()}"
        # Calculate difference
        if self.recorded_quantity is not None and self.counted_quantity is not None:
            self.difference = self.counted_quantity - self.recorded_quantity
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('adjustments:detail', kwargs={'pk': self.pk})
