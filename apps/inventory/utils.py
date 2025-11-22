"""
Stock update utility functions with atomic transactions
"""
from django.db import transaction
from django.db.models import F, Sum
from django.db import models
from .models import Stock, StockMove, Location, Warehouse
from apps.products.models import Product


@transaction.atomic
def update_stock(product, warehouse, location, quantity, move_type, reference, user, notes=''):
    """
    Update stock levels and create stock move entry (atomic transaction)
    
    Args:
        product: Product instance
        warehouse: Warehouse instance
        location: Location instance (optional)
        quantity: Decimal (positive for increase, negative for decrease)
        move_type: 'receipt', 'delivery', 'transfer_in', 'transfer_out', 'adjustment'
        reference: Reference document number
        user: User who performed the action
        notes: Optional notes
    
    Returns:
        Stock instance
    """
    # Get or create stock record
    stock, created = Stock.objects.get_or_create(
        product=product,
        warehouse=warehouse,
        location=location,
        defaults={'quantity': 0}
    )
    
    # Update quantity
    stock.quantity += quantity
    
    # Prevent negative stock (except for adjustments)
    if stock.quantity < 0 and move_type != 'adjustment':
        raise ValueError(f"Insufficient stock for {product.name} in {warehouse.name}")
    
    stock.save()
    
    # Determine from/to locations based on move type
    from_location = None
    to_location = None
    
    if move_type == 'transfer_out':
        from_location = location
    elif move_type == 'transfer_in':
        to_location = location
    elif move_type in ['receipt', 'adjustment']:
        to_location = location
    elif move_type == 'delivery':
        from_location = location
    
    # Create stock move entry (ledger)
    StockMove.objects.create(
        product=product,
        warehouse=warehouse,
        from_location=from_location,
        to_location=to_location,
        move_type=move_type,
        quantity=quantity,
        reference=reference,
        notes=notes,
        created_by=user
    )
    
    return stock


@transaction.atomic
def transfer_stock(product, from_warehouse, from_location, to_warehouse, to_location, quantity, reference, user, notes=''):
    """
    Transfer stock between locations (atomic transaction)
    
    Args:
        product: Product instance
        from_warehouse: Source warehouse
        from_location: Source location
        to_warehouse: Destination warehouse
        to_location: Destination location
        quantity: Decimal (positive quantity to transfer)
        reference: Transfer document number
        user: User who performed the action
        notes: Optional notes
    
    Returns:
        tuple: (from_stock, to_stock)
    """
    # Decrease from source
    from_stock = update_stock(
        product=product,
        warehouse=from_warehouse,
        location=from_location,
        quantity=-quantity,
        move_type='transfer_out',
        reference=reference,
        user=user,
        notes=notes
    )
    
    # Increase in destination
    to_stock = update_stock(
        product=product,
        warehouse=to_warehouse,
        location=to_location,
        quantity=quantity,
        move_type='transfer_in',
        reference=reference,
        user=user,
        notes=notes
    )
    
    return from_stock, to_stock


def get_stock_by_location(product, warehouse=None, location=None):
    """
    Get stock quantity for a product at a specific location
    
    Args:
        product: Product instance
        warehouse: Warehouse instance (optional)
        location: Location instance (optional)
    
    Returns:
        Decimal: Stock quantity
    """
    query = Stock.objects.filter(product=product)
    
    if warehouse:
        query = query.filter(warehouse=warehouse)
    if location:
        query = query.filter(location=location)
    
    result = query.aggregate(total=models.Sum('quantity'))
    return result['total'] or 0

