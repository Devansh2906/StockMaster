from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q, F
from django.db import models
from apps.products.models import Product
from apps.inventory.models import Stock, Warehouse

@login_required
def dashboard_view(request):
    """Main dashboard view with KPIs and overview"""
    # Get KPIs
    total_products = Product.objects.filter(is_active=True).count()
    
    # Stock statistics
    stocks = Stock.objects.select_related('product').filter(product__is_active=True)
    total_stock_quantity = stocks.aggregate(total=Sum('quantity'))['total'] or 0
    
    # Low stock items (quantity > 0 and quantity < 10) - using fixed threshold
    low_stock_items = stocks.filter(quantity__gt=0, quantity__lt=10).count()
    
    # Out of stock items
    out_of_stock_items = stocks.filter(quantity=0).count()
    
    # Recent products (last 5)
    recent_products = Product.objects.filter(is_active=True).order_by('-created_at')[:5]
    
    context = {
        'user': request.user,
        'profile': request.user.profile if hasattr(request.user, 'profile') else None,
        'total_products': total_products,
        'total_stock_quantity': total_stock_quantity,
        'low_stock_items': low_stock_items,
        'out_of_stock_items': out_of_stock_items,
        'recent_products': recent_products,
    }
    
    return render(request, 'dashboard/index.html', context)

