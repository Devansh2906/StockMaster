from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from .models import Delivery, DeliveryLine
from .forms import DeliveryForm, DeliveryLineFormSet
from apps.inventory.utils import update_stock


@login_required
def delivery_list_view(request):
    """List all deliveries"""
    deliveries = Delivery.objects.select_related('warehouse', 'created_by').all()
    
    # Filters
    status = request.GET.get('status')
    if status:
        deliveries = deliveries.filter(status=status)
    
    search = request.GET.get('search')
    if search:
        deliveries = deliveries.filter(delivery_number__icontains=search)
    
    context = {
        'deliveries': deliveries,
        'status_filter': status,
    }
    return render(request, 'deliveries/delivery_list.html', context)


@login_required
def delivery_detail_view(request, pk):
    """Delivery detail view"""
    delivery = get_object_or_404(Delivery, pk=pk)
    context = {
        'delivery': delivery,
    }
    return render(request, 'deliveries/delivery_detail.html', context)


@login_required
def delivery_add_view(request):
    """Add new delivery"""
    if request.method == 'POST':
        form = DeliveryForm(request.POST)
        formset = DeliveryLineFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            delivery = form.save(commit=False)
            delivery.created_by = request.user
            delivery.save()
            formset.instance = delivery
            formset.save()
            messages.success(request, f'Delivery {delivery.delivery_number} created successfully!')
            return redirect('deliveries:list')
    else:
        form = DeliveryForm()
        formset = DeliveryLineFormSet()
    
    return render(request, 'deliveries/delivery_form.html', {'form': form, 'formset': formset, 'title': 'Add Delivery'})


@login_required
def delivery_edit_view(request, pk):
    """Edit delivery"""
    delivery = get_object_or_404(Delivery, pk=pk)
    if delivery.status not in ['draft', 'picking']:
        messages.error(request, 'Only draft or picking deliveries can be edited.')
        return redirect('deliveries:detail', pk=delivery.pk)
    
    if request.method == 'POST':
        form = DeliveryForm(request.POST, instance=delivery)
        formset = DeliveryLineFormSet(request.POST, instance=delivery)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, f'Delivery {delivery.delivery_number} updated successfully!')
            return redirect('deliveries:list')
    else:
        form = DeliveryForm(instance=delivery)
        formset = DeliveryLineFormSet(instance=delivery)
    
    return render(request, 'deliveries/delivery_form.html', {'form': form, 'formset': formset, 'delivery': delivery, 'title': 'Edit Delivery'})


@login_required
def delivery_update_status_view(request, pk, status):
    """Update delivery status (pick, pack)"""
    delivery = get_object_or_404(Delivery, pk=pk)
    
    valid_transitions = {
        'draft': ['picking'],
        'picking': ['ready'],
        'ready': ['done'],
    }
    
    if delivery.status not in valid_transitions:
        messages.error(request, 'Invalid status transition.')
        return redirect('deliveries:detail', pk=delivery.pk)
    
    if status not in valid_transitions[delivery.status]:
        messages.error(request, f'Cannot change status from {delivery.get_status_display()} to {status}.')
        return redirect('deliveries:detail', pk=delivery.pk)
    
    delivery.status = status
    delivery.save()
    messages.success(request, f'Delivery status updated to {delivery.get_status_display()}.')
    
    return redirect('deliveries:detail', pk=delivery.pk)


@login_required
@transaction.atomic
def delivery_validate_view(request, pk):
    """Validate delivery and decrease stock"""
    delivery = get_object_or_404(Delivery, pk=pk)
    
    if delivery.status != 'ready':
        messages.error(request, 'Only ready deliveries can be validated.')
        return redirect('deliveries:detail', pk=delivery.pk)
    
    if not delivery.lines.exists():
        messages.error(request, 'Delivery must have at least one line item.')
        return redirect('deliveries:detail', pk=delivery.pk)
    
    try:
        # Check stock availability first
        for line in delivery.lines.all():
            available = line.get_available_stock()
            if available < line.quantity:
                raise ValueError(f"Insufficient stock for {line.product.name}. Available: {available}, Required: {line.quantity}")
        
        # Update stock for each line
        for line in delivery.lines.all():
            update_stock(
                product=line.product,
                warehouse=delivery.warehouse,
                location=delivery.location,
                quantity=-line.quantity,
                move_type='delivery',
                reference=delivery.delivery_number,
                user=request.user,
                notes=f'Delivery to {delivery.customer}'
            )
        
        # Mark delivery as done
        delivery.status = 'done'
        delivery.validated_at = timezone.now()
        delivery.validated_by = request.user
        delivery.save()
        
        messages.success(request, f'Delivery {delivery.delivery_number} validated successfully! Stock updated.')
        
    except ValueError as e:
        messages.error(request, f'Error: {str(e)}')
    except Exception as e:
        messages.error(request, f'Error validating delivery: {str(e)}')
    
    return redirect('deliveries:detail', pk=delivery.pk)
