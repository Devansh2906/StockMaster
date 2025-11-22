from django.urls import path
from . import views

app_name = 'receipts'

urlpatterns = [
    path('', views.receipt_list_view, name='list'),
    path('add/', views.receipt_add_view, name='add'),
    path('<int:pk>/', views.receipt_detail_view, name='detail'),
    path('<int:pk>/edit/', views.receipt_edit_view, name='edit'),
    path('<int:pk>/validate/', views.receipt_validate_view, name='validate'),
]

