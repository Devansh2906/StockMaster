from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from .models import InternalTransfer, TransferLine
from .forms import TransferForm, TransferLineFormSet
from apps.inventory.utils import transfer_stock, update_stock


@login_required
def transfer_list_view(request):
    """List all transfers"""
    transfers = InternalTransfer.objects.select_related('source_warehouse', 'destination_warehouse', 'created_by').all()
    
    # Filters
    status = request.GET.get('status')
    if status:
        transfers = transfers.filter(status=status)
    
    search = request.GET.get('search')
    if search:
        transfers = transfers.filter(transfer_number__icontains=search)
    
    context = {
        'transfers': transfers,
        'status_filter': status,
    }
    return render(request, 'transfers/transfer_list.html', context)


@login_required
def transfer_detail_view(request, pk):
    """Transfer detail view"""
    transfer = get_object_or_404(InternalTransfer, pk=pk)
    context = {
        'transfer': transfer,
    }
    return render(request, 'transfers/transfer_detail.html', context)


@login_required
def transfer_add_view(request):
    """Add new transfer"""
    if request.method == 'POST':
        form = TransferForm(request.POST)
        formset = TransferLineFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            transfer = form.save(commit=False)
            transfer.created_by = request.user
            transfer.save()
            formset.instance = transfer
            formset.save()
            messages.success(request, f'Transfer {transfer.transfer_number} created successfully!')
            return redirect('transfers:list')
    else:
        form = TransferForm()
        formset = TransferLineFormSet()
    
    return render(request, 'transfers/transfer_form.html', {'form': form, 'formset': formset, 'title': 'Add Transfer'})


@login_required
def transfer_edit_view(request, pk):
    """Edit transfer"""
    transfer = get_object_or_404(InternalTransfer, pk=pk)
    if transfer.status != 'draft':
        messages.error(request, 'Only draft transfers can be edited.')
        return redirect('transfers:detail', pk=transfer.pk)
    
    if request.method == 'POST':
        form = TransferForm(request.POST, instance=transfer)
        formset = TransferLineFormSet(request.POST, instance=transfer)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, f'Transfer {transfer.transfer_number} updated successfully!')
            return redirect('transfers:list')
    else:
        form = TransferForm(instance=transfer)
        formset = TransferLineFormSet(instance=transfer)
    
    return render(request, 'transfers/transfer_form.html', {'form': form, 'formset': formset, 'transfer': transfer, 'title': 'Edit Transfer'})


@login_required
@transaction.atomic
def transfer_validate_view(request, pk):
    """Validate transfer and move stock"""
    transfer = get_object_or_404(InternalTransfer, pk=pk)
    
    if transfer.status != 'waiting':
        messages.error(request, 'Only waiting transfers can be validated.')
        return redirect('transfers:detail', pk=transfer.pk)
    
    if not transfer.lines.exists():
        messages.error(request, 'Transfer must have at least one line item.')
        return redirect('transfers:detail', pk=transfer.pk)
    
    try:
        # Check stock availability first
        for line in transfer.lines.all():
            available = line.get_available_stock()
            if available < line.quantity:
                raise ValueError(f"Insufficient stock for {line.product.name} at source. Available: {available}, Required: {line.quantity}")
        
        # Transfer stock for each line
        for line in transfer.lines.all():
            transfer_stock(
                product=line.product,
                from_warehouse=transfer.source_warehouse,
                from_location=transfer.source_location,
                to_warehouse=transfer.destination_warehouse,
                to_location=transfer.destination_location,
                quantity=line.quantity,
                reference=transfer.transfer_number,
                user=request.user,
                notes=transfer.notes
            )
        
        # Mark transfer as done
        transfer.status = 'done'
        transfer.validated_at = timezone.now()
        transfer.validated_by = request.user
        transfer.save()
        
        messages.success(request, f'Transfer {transfer.transfer_number} completed successfully! Stock moved.')
        
    except ValueError as e:
        messages.error(request, f'Error: {str(e)}')
    except Exception as e:
        messages.error(request, f'Error validating transfer: {str(e)}')
    
    return redirect('transfers:detail', pk=transfer.pk)
