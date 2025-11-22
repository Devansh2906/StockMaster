"""
Dashboard API Views
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Count, Q, F
from django.db import models
from apps.products.models import Product
from apps.inventory.models import Stock, Warehouse
from apps.receipts.models import Receipt
from apps.deliveries.models import Delivery
from apps.transfers.models import InternalTransfer
from apps.adjustments.models import StockAdjustment


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_summary(request):
    """Dashboard KPI summary"""
    
    # Total Products
    total_products = Product.objects.filter(is_active=True).count()
    
    # Total Stock Quantity
    total_stock_quantity = Stock.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0
    
    # Low Stock Items (quantity > 0 and quantity < 10) - using fixed threshold
    low_stock_items = Product.objects.filter(
        is_active=True
    ).annotate(
        total_stock=Sum('stock__quantity')
    ).filter(
        total_stock__gt=0,
        total_stock__lt=10
    ).count()
    
    # Out of Stock Items
    out_of_stock_items = Product.objects.filter(
        is_active=True
    ).annotate(
        total_stock=Sum('stock__quantity')
    ).filter(
        Q(total_stock__isnull=True) | Q(total_stock=0)
    ).count()
    
    # Recent Products (last 10)
    recent_products = Product.objects.filter(
        is_active=True
    ).order_by('-created_at')[:10].values('id', 'name', 'sku', 'created_at')
    
    # Recent Activity
    recent_receipts = Receipt.objects.order_by('-created_at')[:5].values(
        'id', 'receipt_number', 'supplier', 'status', 'created_at'
    )
    recent_deliveries = Delivery.objects.order_by('-created_at')[:5].values(
        'id', 'delivery_number', 'customer', 'status', 'created_at'
    )
    recent_transfers = InternalTransfer.objects.order_by('-created_at')[:5].values(
        'id', 'transfer_number', 'status', 'created_at'
    )
    
    # Warehouse Summary
    warehouses = Warehouse.objects.filter(is_active=True).annotate(
        total_stock=Sum('stock__quantity'),
        product_count=Count('stock__product', distinct=True)
    ).values('id', 'name', 'code', 'total_stock', 'product_count')
    
    return Response({
        'kpis': {
            'total_products': total_products,
            'total_stock_quantity': float(total_stock_quantity),
            'low_stock_items': low_stock_items,
            'out_of_stock_items': out_of_stock_items,
        },
        'recent_products': list(recent_products),
        'recent_activity': {
            'receipts': list(recent_receipts),
            'deliveries': list(recent_deliveries),
            'transfers': list(recent_transfers),
        },
        'warehouses': list(warehouses),
    })

