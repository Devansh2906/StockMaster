from django.urls import path
from . import views

app_name = 'adjustments'

urlpatterns = [
    path('', views.adjustment_list_view, name='list'),
    path('add/', views.adjustment_add_view, name='add'),
    path('<int:pk>/', views.adjustment_detail_view, name='detail'),
]

