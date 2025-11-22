from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import transaction
from .models import Receipt, ReceiptLine
from .forms import ReceiptForm, ReceiptLineFormSet
from apps.inventory.utils import update_stock


@login_required
def receipt_list_view(request):
    """List all receipts"""
    receipts = Receipt.objects.select_related('warehouse', 'created_by').all()
    
    # Filters
    status = request.GET.get('status')
    if status:
        receipts = receipts.filter(status=status)
    
    search = request.GET.get('search')
    if search:
        receipts = receipts.filter(receipt_number__icontains=search)
    
    context = {
        'receipts': receipts,
        'status_filter': status,
    }
    return render(request, 'receipts/receipt_list.html', context)


@login_required
def receipt_detail_view(request, pk):
    """Receipt detail view"""
    receipt = get_object_or_404(Receipt, pk=pk)
    context = {
        'receipt': receipt,
    }
    return render(request, 'receipts/receipt_detail.html', context)


@login_required
def receipt_add_view(request):
    """Add new receipt"""
    if request.method == 'POST':
        form = ReceiptForm(request.POST)
        formset = ReceiptLineFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            receipt = form.save(commit=False)
            receipt.created_by = request.user
            receipt.save()
            formset.instance = receipt
            formset.save()
            messages.success(request, f'Receipt {receipt.receipt_number} created successfully!')
            return redirect('receipts:list')
    else:
        form = ReceiptForm()
        formset = ReceiptLineFormSet()
    
    return render(request, 'receipts/receipt_form.html', {'form': form, 'formset': formset, 'title': 'Add Receipt'})


@login_required
def receipt_edit_view(request, pk):
    """Edit receipt"""
    receipt = get_object_or_404(Receipt, pk=pk)
    if receipt.status != 'draft':
        messages.error(request, 'Only draft receipts can be edited.')
        return redirect('receipts:detail', pk=receipt.pk)
    
    if request.method == 'POST':
        form = ReceiptForm(request.POST, instance=receipt)
        formset = ReceiptLineFormSet(request.POST, instance=receipt)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, f'Receipt {receipt.receipt_number} updated successfully!')
            return redirect('receipts:list')
    else:
        form = ReceiptForm(instance=receipt)
        formset = ReceiptLineFormSet(instance=receipt)
    
    return render(request, 'receipts/receipt_form.html', {'form': form, 'formset': formset, 'receipt': receipt, 'title': 'Edit Receipt'})


@login_required
@transaction.atomic
def receipt_validate_view(request, pk):
    """Validate receipt and increase stock"""
    receipt = get_object_or_404(Receipt, pk=pk)
    
    if receipt.status != 'ready':
        messages.error(request, 'Only ready receipts can be validated.')
        return redirect('receipts:detail', pk=receipt.pk)
    
    if not receipt.lines.exists():
        messages.error(request, 'Receipt must have at least one line item.')
        return redirect('receipts:detail', pk=receipt.pk)
    
    try:
        # Update stock for each line
        for line in receipt.lines.all():
            update_stock(
                product=line.product,
                warehouse=receipt.warehouse,
                location=receipt.location,
                quantity=line.quantity,
                move_type='receipt',
                reference=receipt.receipt_number,
                user=request.user,
                notes=f'Receipt from {receipt.supplier}'
            )
        
        # Mark receipt as done
        receipt.status = 'done'
        receipt.validated_at = timezone.now()
        receipt.validated_by = request.user
        receipt.save()
        
        messages.success(request, f'Receipt {receipt.receipt_number} validated successfully! Stock updated.')
        
    except ValueError as e:
        messages.error(request, f'Error: {str(e)}')
    except Exception as e:
        messages.error(request, f'Error validating receipt: {str(e)}')
    
    return redirect('receipts:detail', pk=receipt.pk)
