"""
Django REST Framework Serializers
"""
from rest_framework import serializers
from django.contrib.auth.models import User
from apps.accounts.models import UserProfile
from apps.products.models import Product, Category
from apps.inventory.models import Warehouse, Location, Stock, StockMove
from apps.receipts.models import Receipt, ReceiptLine
from apps.deliveries.models import Delivery, DeliveryLine
from apps.transfers.models import InternalTransfer, TransferLine
from apps.adjustments.models import StockAdjustment


class UserProfileSerializer(serializers.ModelSerializer):
    """User Profile Serializer"""
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = UserProfile
        fields = ['id', 'phone', 'role', 'profile_picture', 'is_active', 'full_name']
    
    def get_full_name(self, obj):
        return obj.user.get_full_name() if obj.user else ''


class UserSerializer(serializers.ModelSerializer):
    """User Serializer"""
    profile = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'profile']
        read_only_fields = ['id']


class CategorySerializer(serializers.ModelSerializer):
    """Category Serializer"""
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent', 'description', 'created_at']


class ProductSerializer(serializers.ModelSerializer):
    """Product Serializer"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    total_stock = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'sku', 'category', 'category_name', 'unit_of_measure',
            'description', 'image', 'image_url', 'total_stock',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_total_stock(self, obj):
        return float(obj.get_total_stock())
    
    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class WarehouseSerializer(serializers.ModelSerializer):
    """Warehouse Serializer"""
    class Meta:
        model = Warehouse
        fields = ['id', 'name', 'code', 'address', 'contact_person', 'phone', 'is_active', 'created_at']


class LocationSerializer(serializers.ModelSerializer):
    """Location Serializer"""
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    
    class Meta:
        model = Location
        fields = ['id', 'name', 'code', 'warehouse', 'warehouse_name', 'description', 'is_active', 'created_at']


class StockSerializer(serializers.ModelSerializer):
    """Stock Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True, allow_null=True)
    
    class Meta:
        model = Stock
        fields = [
            'id', 'product', 'product_name', 'product_sku', 'warehouse', 'warehouse_name',
            'location', 'location_name', 'quantity', 'updated_at'
        ]


class StockMoveSerializer(serializers.ModelSerializer):
    """Stock Move (Ledger) Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    from_location_name = serializers.CharField(source='from_location.name', read_only=True, allow_null=True)
    to_location_name = serializers.CharField(source='to_location.name', read_only=True, allow_null=True)
    created_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = StockMove
        fields = [
            'id', 'product', 'product_name', 'product_sku', 'warehouse', 'warehouse_name',
            'from_location', 'from_location_name', 'to_location', 'to_location_name',
            'move_type', 'quantity', 'reference', 'notes', 'created_by', 'created_by_name', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
    
    def get_created_by_name(self, obj):
        return obj.created_by.get_full_name() if obj.created_by else 'System'


class ReceiptLineSerializer(serializers.ModelSerializer):
    """Receipt Line Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    total = serializers.SerializerMethodField()
    
    class Meta:
        model = ReceiptLine
        fields = ['id', 'product', 'product_name', 'product_sku', 'quantity', 'unit_price', 'total']
    
    def get_total(self, obj):
        return float(obj.get_total())


class ReceiptSerializer(serializers.ModelSerializer):
    """Receipt Serializer"""
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True, allow_null=True)
    created_by_name = serializers.SerializerMethodField()
    validated_by_name = serializers.CharField(source='validated_by.get_full_name', read_only=True, allow_null=True)
    lines = ReceiptLineSerializer(many=True, read_only=True)
    
    class Meta:
        model = Receipt
        fields = [
            'id', 'receipt_number', 'supplier', 'warehouse', 'warehouse_name',
            'location', 'location_name', 'expected_date', 'status', 'notes',
            'created_by', 'created_by_name', 'validated_by', 'validated_by_name',
            'created_at', 'validated_at', 'lines'
        ]
        read_only_fields = ['id', 'receipt_number', 'created_at', 'validated_at']


class DeliveryLineSerializer(serializers.ModelSerializer):
    """Delivery Line Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    available_stock = serializers.SerializerMethodField()
    
    class Meta:
        model = DeliveryLine
        fields = ['id', 'product', 'product_name', 'product_sku', 'quantity', 'available_stock']
    
    def get_available_stock(self, obj):
        return float(obj.get_available_stock())


class DeliverySerializer(serializers.ModelSerializer):
    """Delivery Serializer"""
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True, allow_null=True)
    created_by_name = serializers.SerializerMethodField()
    validated_by_name = serializers.CharField(source='validated_by.get_full_name', read_only=True, allow_null=True)
    lines = DeliveryLineSerializer(many=True, read_only=True)
    
    class Meta:
        model = Delivery
        fields = [
            'id', 'delivery_number', 'customer', 'warehouse', 'warehouse_name',
            'location', 'location_name', 'delivery_date', 'status', 'notes',
            'created_by', 'created_by_name', 'validated_by', 'validated_by_name',
            'created_at', 'validated_at', 'lines'
        ]
        read_only_fields = ['id', 'delivery_number', 'created_at', 'validated_at']


class TransferLineSerializer(serializers.ModelSerializer):
    """Transfer Line Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    available_stock = serializers.SerializerMethodField()
    
    class Meta:
        model = TransferLine
        fields = ['id', 'product', 'product_name', 'product_sku', 'quantity', 'available_stock']
    
    def get_available_stock(self, obj):
        return float(obj.get_available_stock())


class TransferSerializer(serializers.ModelSerializer):
    """Internal Transfer Serializer"""
    source_warehouse_name = serializers.CharField(source='source_warehouse.name', read_only=True)
    destination_warehouse_name = serializers.CharField(source='destination_warehouse.name', read_only=True)
    source_location_name = serializers.CharField(source='source_location.name', read_only=True, allow_null=True)
    destination_location_name = serializers.CharField(source='destination_location.name', read_only=True, allow_null=True)
    created_by_name = serializers.SerializerMethodField()
    validated_by_name = serializers.CharField(source='validated_by.get_full_name', read_only=True, allow_null=True)
    lines = TransferLineSerializer(many=True, read_only=True)
    
    class Meta:
        model = InternalTransfer
        fields = [
            'id', 'transfer_number', 'source_warehouse', 'source_warehouse_name',
            'source_location', 'source_location_name', 'destination_warehouse', 'destination_warehouse_name',
            'destination_location', 'destination_location_name', 'scheduled_date', 'status', 'notes',
            'created_by', 'created_by_name', 'validated_by', 'validated_by_name',
            'created_at', 'validated_at', 'lines'
        ]
        read_only_fields = ['id', 'transfer_number', 'created_at', 'validated_at']


class AdjustmentSerializer(serializers.ModelSerializer):
    """Stock Adjustment Serializer"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    location_name = serializers.CharField(source='location.name', read_only=True, allow_null=True)
    created_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = StockAdjustment
        fields = [
            'id', 'adjustment_number', 'product', 'product_name', 'product_sku',
            'warehouse', 'warehouse_name', 'location', 'location_name',
            'recorded_quantity', 'counted_quantity', 'difference', 'reason', 'notes',
            'created_by', 'created_by_name', 'created_at'
        ]
        read_only_fields = ['id', 'adjustment_number', 'created_at']
    
    def get_created_by_name(self, obj):
        return obj.created_by.get_full_name() if obj.created_by else 'System'

