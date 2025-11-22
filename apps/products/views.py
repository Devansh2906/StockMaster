from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, F
from .models import Product, Category
from .forms import ProductForm
from apps.inventory.models import Stock


@login_required
def product_list_view(request):
    """List all products"""
    products = Product.objects.filter(is_active=True).select_related('category').annotate(
        total_quantity=Sum('stocks__quantity')
    )
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(sku__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    
    categories = Category.objects.all()
    
    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }
    return render(request, 'products/product_list.html', context)


@login_required
def product_detail_view(request, pk):
    """Product detail view"""
    product = get_object_or_404(Product, pk=pk)
    context = {
        'product': product,
    }
    return render(request, 'products/product_detail.html', context)


@login_required
def product_add_view(request):
    """Add new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            # Ensure product is active
            product.is_active = True
            product.save()
            messages.success(request, f'Product "{product.name}" created successfully!')
            return redirect('products:list')  # Redirect to list instead of detail
    else:
        form = ProductForm()
    
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Add Product'})


@login_required
def product_edit_view(request, pk):
    """Edit product"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" updated successfully!')
            return redirect('products:detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    
    return render(request, 'products/product_form.html', {'form': form, 'product': product, 'title': 'Edit Product'})


@login_required
def product_delete_view(request, pk):
    """Delete product (soft delete)"""
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.is_active = False
        product.save()
        messages.success(request, f'Product "{product.name}" deleted successfully!')
        return redirect('products:list')
    
    return render(request, 'products/product_confirm_delete.html', {'product': product})

