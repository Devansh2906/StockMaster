from django.contrib import admin
from .models import Warehouse, Location, Stock, StockMove


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'code', 'address']


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'warehouse', 'is_active', 'created_at']
    list_filter = ['warehouse', 'is_active', 'created_at']
    search_fields = ['name', 'code']


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'location', 'quantity', 'updated_at']
    list_filter = ['warehouse', 'updated_at']
    search_fields = ['product__name', 'product__sku']


@admin.register(StockMove)
class StockMoveAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'move_type', 'quantity', 'reference', 'created_at', 'created_by']
    list_filter = ['move_type', 'created_at', 'warehouse']
    search_fields = ['product__name', 'reference']
    readonly_fields = ['created_at']

