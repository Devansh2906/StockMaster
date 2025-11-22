from django.urls import path
from . import views

app_name = 'transfers'

urlpatterns = [
    path('', views.transfer_list_view, name='list'),
    path('add/', views.transfer_add_view, name='add'),
    path('<int:pk>/', views.transfer_detail_view, name='detail'),
    path('<int:pk>/edit/', views.transfer_edit_view, name='edit'),
    path('<int:pk>/validate/', views.transfer_validate_view, name='validate'),
]

