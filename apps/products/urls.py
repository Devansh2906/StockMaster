from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list_view, name='list'),
    path('add/', views.product_add_view, name='add'),
    path('<int:pk>/', views.product_detail_view, name='detail'),
    path('<int:pk>/edit/', views.product_edit_view, name='edit'),
    path('<int:pk>/delete/', views.product_delete_view, name='delete'),
]

