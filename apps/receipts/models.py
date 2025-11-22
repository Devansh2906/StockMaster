from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
import uuid


class Receipt(models.Model):
    """Receipt Model - Incoming Stock"""
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('waiting', 'Waiting'),
        ('ready', 'Ready'),
        ('done', 'Done'),
        ('canceled', 'Canceled'),
    ]
    
    receipt_number = models.CharField(max_length=50, unique=True, editable=False)
    supplier = models.CharField(max_length=255)
    warehouse = models.ForeignKey('inventory.Warehouse', on_delete=models.CASCADE, related_name='receipts')
    location = models.ForeignKey('inventory.Location', on_delete=models.SET_NULL, null=True, blank=True, related_name='receipts')
    expected_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_receipts')
    created_at = models.DateTimeField(auto_now_add=True)
    validated_at = models.DateTimeField(null=True, blank=True)
    validated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='validated_receipts')
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Receipt {self.receipt_number} - {self.supplier}"
    
    def save(self, *args, **kwargs):
        if not self.receipt_number:
            self.receipt_number = f"REC-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('receipts:detail', kwargs={'pk': self.pk})
    
    def get_total_quantity(self):
        """Get total quantity of all items"""
        return self.lines.aggregate(total=models.Sum('quantity'))['total'] or 0


class ReceiptLine(models.Model):
    """Receipt Line Item"""
    receipt = models.ForeignKey(Receipt, on_delete=models.CASCADE, related_name='lines')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    class Meta:
        ordering = ['id']
    
    def __str__(self):
        return f"{self.receipt.receipt_number} - {self.product.name} x {self.quantity}"
    
    def get_total(self):
        """Get line total"""
        if self.unit_price:
            return self.quantity * self.unit_price
        return 0
