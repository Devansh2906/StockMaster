from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from apps.inventory.models import StockMove
from apps.products.models import Product
from apps.inventory.models import Warehouse


@login_required
def move_history_view(request):
    """Stock movement history/ledger"""
    moves = StockMove.objects.select_related('product', 'warehouse', 'from_location', 'to_location', 'created_by').all()
    
    # Filters
    product_id = request.GET.get('product')
    if product_id:
        moves = moves.filter(product_id=product_id)
    
    warehouse_id = request.GET.get('warehouse')
    if warehouse_id:
        moves = moves.filter(warehouse_id=warehouse_id)
    
    move_type = request.GET.get('move_type')
    if move_type:
        moves = moves.filter(move_type=move_type)
    
    search = request.GET.get('search')
    if search:
        moves = moves.filter(
            Q(product__name__icontains=search) |
            Q(product__sku__icontains=search) |
            Q(reference__icontains=search)
        )
    
    # Date range
    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    if date_from:
        moves = moves.filter(created_at__gte=date_from)
    if date_to:
        moves = moves.filter(created_at__lte=date_to)
    
    context = {
        'moves': moves[:100],  # Limit to 100 most recent
        'products': Product.objects.filter(is_active=True),
        'warehouses': Warehouse.objects.filter(is_active=True),
        'move_types': StockMove.MOVE_TYPE_CHOICES,
    }
    return render(request, 'history/move_history.html', context)
