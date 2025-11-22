from django.urls import path
from . import views

app_name = 'deliveries'

urlpatterns = [
    path('', views.delivery_list_view, name='list'),
    path('add/', views.delivery_add_view, name='add'),
    path('<int:pk>/', views.delivery_detail_view, name='detail'),
    path('<int:pk>/edit/', views.delivery_edit_view, name='edit'),
    path('<int:pk>/status/<str:status>/', views.delivery_update_status_view, name='update_status'),
    path('<int:pk>/validate/', views.delivery_validate_view, name='validate'),
]

