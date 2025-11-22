"""
Django REST Framework API Views
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q, Sum, Count
from django.utils import timezone
from datetime import timedelta

from apps.products.models import Product, Category
from apps.inventory.models import Warehouse, Location, Stock, StockMove
from apps.receipts.models import Receipt, ReceiptLine
from apps.deliveries.models import Delivery, DeliveryLine
from apps.transfers.models import InternalTransfer, TransferLine
from apps.adjustments.models import StockAdjustment
from apps.inventory.utils import update_stock, transfer_stock

from .serializers import (
    ProductSerializer, CategorySerializer,
    WarehouseSerializer, LocationSerializer, StockSerializer, StockMoveSerializer,
    ReceiptSerializer, ReceiptLineSerializer,
    DeliverySerializer, DeliveryLineSerializer,
    TransferSerializer, TransferLineSerializer,
    AdjustmentSerializer,
)


class ProductViewSet(viewsets.ModelViewSet):
    """Product ViewSet"""
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['category', 'is_active']
    search_fields = ['name', 'sku', 'description']
    ordering_fields = ['name', 'sku', 'created_at']
    ordering = ['name']
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


class CategoryViewSet(viewsets.ModelViewSet):
    """Category ViewSet"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name', 'description']
    ordering = ['name']


class WarehouseViewSet(viewsets.ModelViewSet):
    """Warehouse ViewSet"""
    queryset = Warehouse.objects.filter(is_active=True)
    serializer_class = WarehouseSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['is_active']
    search_fields = ['name', 'code', 'address']
    ordering = ['name']


class LocationViewSet(viewsets.ModelViewSet):
    """Location ViewSet"""
    queryset = Location.objects.filter(is_active=True)
    serializer_class = LocationSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['warehouse', 'is_active']
    search_fields = ['name', 'code', 'description']
    ordering = ['warehouse', 'name']


class StockViewSet(viewsets.ReadOnlyModelViewSet):
    """Stock ViewSet (Read-only)"""
    queryset = Stock.objects.select_related('product', 'warehouse', 'location')
    serializer_class = StockSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['product', 'warehouse', 'location']
    search_fields = ['product__name', 'product__sku']
    ordering = ['product__name']


class StockMoveViewSet(viewsets.ReadOnlyModelViewSet):
    """Stock Move (Ledger) ViewSet (Read-only)"""
    queryset = StockMove.objects.select_related('product', 'warehouse', 'from_location', 'to_location', 'created_by')
    serializer_class = StockMoveSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['product', 'warehouse', 'move_type']
    search_fields = ['product__name', 'product__sku', 'reference']
    ordering = ['-created_at']


class ReceiptViewSet(viewsets.ModelViewSet):
    """Receipt ViewSet"""
    queryset = Receipt.objects.select_related('warehouse', 'location', 'created_by', 'validated_by').prefetch_related('lines')
    serializer_class = ReceiptSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['status', 'warehouse']
    search_fields = ['receipt_number', 'supplier']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        """Validate receipt and update stock"""
        receipt = self.get_object()
        if receipt.status != 'ready':
            return Response({'error': 'Only ready receipts can be validated'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not receipt.lines.exists():
            return Response({'error': 'Receipt must have at least one line item'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.db import transaction
            with transaction.atomic():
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
                
                receipt.status = 'done'
                receipt.validated_at = timezone.now()
                receipt.validated_by = request.user
                receipt.save()
            
            serializer = self.get_serializer(receipt)
            return Response(serializer.data)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class DeliveryViewSet(viewsets.ModelViewSet):
    """Delivery ViewSet"""
    queryset = Delivery.objects.select_related('warehouse', 'location', 'created_by', 'validated_by').prefetch_related('lines')
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['status', 'warehouse']
    search_fields = ['delivery_number', 'customer']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        """Validate delivery and update stock"""
        delivery = self.get_object()
        if delivery.status != 'ready':
            return Response({'error': 'Only ready deliveries can be validated'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not delivery.lines.exists():
            return Response({'error': 'Delivery must have at least one line item'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.db import transaction
            with transaction.atomic():
                # Check stock availability
                for line in delivery.lines.all():
                    available = line.get_available_stock()
                    if available < line.quantity:
                        return Response({
                            'error': f'Insufficient stock for {line.product.name}. Available: {available}, Required: {line.quantity}'
                        }, status=status.HTTP_400_BAD_REQUEST)
                
                # Update stock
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
                
                delivery.status = 'done'
                delivery.validated_at = timezone.now()
                delivery.validated_by = request.user
                delivery.save()
            
            serializer = self.get_serializer(delivery)
            return Response(serializer.data)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class TransferViewSet(viewsets.ModelViewSet):
    """Internal Transfer ViewSet"""
    queryset = InternalTransfer.objects.select_related(
        'source_warehouse', 'destination_warehouse', 'source_location', 'destination_location',
        'created_by', 'validated_by'
    ).prefetch_related('lines')
    serializer_class = TransferSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['status', 'source_warehouse', 'destination_warehouse']
    search_fields = ['transfer_number']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        """Validate transfer and move stock"""
        transfer = self.get_object()
        if transfer.status != 'waiting':
            return Response({'error': 'Only waiting transfers can be validated'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not transfer.lines.exists():
            return Response({'error': 'Transfer must have at least one line item'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from django.db import transaction
            with transaction.atomic():
                # Check stock availability
                for line in transfer.lines.all():
                    available = line.get_available_stock()
                    if available < line.quantity:
                        return Response({
                            'error': f'Insufficient stock for {line.product.name} at source. Available: {available}, Required: {line.quantity}'
                        }, status=status.HTTP_400_BAD_REQUEST)
                
                # Transfer stock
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
                
                transfer.status = 'done'
                transfer.validated_at = timezone.now()
                transfer.validated_by = request.user
                transfer.save()
            
            serializer = self.get_serializer(transfer)
            return Response(serializer.data)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class AdjustmentViewSet(viewsets.ModelViewSet):
    """Stock Adjustment ViewSet"""
    queryset = StockAdjustment.objects.select_related('product', 'warehouse', 'location', 'created_by')
    serializer_class = AdjustmentSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['product', 'warehouse', 'reason']
    search_fields = ['adjustment_number', 'product__name', 'product__sku']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        adjustment = serializer.save(created_by=self.request.user)
        
        # Get recorded quantity
        from apps.inventory.models import Stock
        try:
            stock = Stock.objects.get(
                product=adjustment.product,
                warehouse=adjustment.warehouse,
                location=adjustment.location
            )
            adjustment.recorded_quantity = stock.quantity
        except Stock.DoesNotExist:
            adjustment.recorded_quantity = 0
        
        adjustment.difference = adjustment.counted_quantity - adjustment.recorded_quantity
        adjustment.save()
        
        # Update stock
        try:
            update_stock(
                product=adjustment.product,
                warehouse=adjustment.warehouse,
                location=adjustment.location,
                quantity=adjustment.difference,
                move_type='adjustment',
                reference=adjustment.adjustment_number,
                user=self.request.user,
                notes=f'Adjustment: {adjustment.get_reason_display()} - {adjustment.notes}'
            )
        except Exception as e:
            pass  # Log error but don't fail the request
