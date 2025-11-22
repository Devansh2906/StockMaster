from django.db import models
from django.urls import reverse


class Category(models.Model):
    """Product Category Model"""
    name = models.CharField(max_length=100, unique=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='children')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Product(models.Model):
    """Product Model"""
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True, help_text='Stock Keeping Unit')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    unit_of_measure = models.CharField(max_length=20, default='pcs', help_text='e.g., kg, pcs, liters')
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.sku})"
    
    def get_absolute_url(self):
        return reverse('products:detail', kwargs={'pk': self.pk})
    
    def get_total_stock(self):
        """Get total stock across all warehouses"""
        from apps.inventory.models import Stock
        from django.db.models import Sum
        total = Stock.objects.filter(product=self).aggregate(total=Sum('quantity'))
        return total['total'] or 0

