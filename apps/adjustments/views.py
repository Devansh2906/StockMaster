from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import StockAdjustment
from .forms import AdjustmentForm
from apps.inventory.utils import update_stock
from apps.inventory.models import Stock


@login_required
def adjustment_list_view(request):
    """List all adjustments"""
    adjustments = StockAdjustment.objects.select_related('product', 'warehouse', 'created_by').all()
    
    # Filters
    search = request.GET.get('search')
    if search:
        adjustments = adjustments.filter(adjustment_number__icontains=search)
    
    context = {
        'adjustments': adjustments,
    }
    return render(request, 'adjustments/adjustment_list.html', context)


@login_required
def adjustment_detail_view(request, pk):
    """Adjustment detail view"""
    adjustment = get_object_or_404(StockAdjustment, pk=pk)
    context = {
        'adjustment': adjustment,
    }
    return render(request, 'adjustments/adjustment_detail.html', context)


@login_required
@transaction.atomic
def adjustment_add_view(request):
    """Add new adjustment"""
    if request.method == 'POST':
        form = AdjustmentForm(request.POST)
        if form.is_valid():
            adjustment = form.save(commit=False)
            adjustment.created_by = request.user
            
            # Get recorded quantity
            try:
                stock = Stock.objects.get(
                    product=adjustment.product,
                    warehouse=adjustment.warehouse,
                    location=adjustment.location
                )
                adjustment.recorded_quantity = stock.quantity
            except Stock.DoesNotExist:
                adjustment.recorded_quantity = 0
            
            # Calculate difference
            adjustment.difference = adjustment.counted_quantity - adjustment.recorded_quantity
            adjustment.save()
            
            # Update stock with difference
            try:
                from apps.inventory.utils import update_stock
                update_stock(
                    product=adjustment.product,
                    warehouse=adjustment.warehouse,
                    location=adjustment.location,
                    quantity=adjustment.difference,
                    move_type='adjustment',
                    reference=adjustment.adjustment_number,
                    user=request.user,
                    notes=f'Adjustment: {adjustment.get_reason_display()} - {adjustment.notes}'
                )
                messages.success(request, f'Adjustment {adjustment.adjustment_number} created successfully! Stock updated.')
                return redirect('adjustments:list')
            except Exception as e:
                messages.error(request, f'Error updating stock: {str(e)}')
    else:
        form = AdjustmentForm()
    
    return render(request, 'adjustments/adjustment_form.html', {'form': form, 'title': 'Add Adjustment'})
