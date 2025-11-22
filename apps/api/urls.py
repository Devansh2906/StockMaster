"""
API URL Configuration
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    ProductViewSet, CategoryViewSet,
    WarehouseViewSet, LocationViewSet, StockViewSet, StockMoveViewSet,
    ReceiptViewSet, DeliveryViewSet, TransferViewSet, AdjustmentViewSet,
)
from .dashboard_views import dashboard_summary

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'warehouses', WarehouseViewSet, basename='warehouse')
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'stock', StockViewSet, basename='stock')
router.register(r'moves', StockMoveViewSet, basename='move')
router.register(r'receipts', ReceiptViewSet, basename='receipt')
router.register(r'deliveries', DeliveryViewSet, basename='delivery')
router.register(r'transfers', TransferViewSet, basename='transfer')
router.register(r'adjustments', AdjustmentViewSet, basename='adjustment')

app_name = 'api'

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', dashboard_summary, name='dashboard-summary'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

