from django.urls import path
from . import views

app_name = 'history'

urlpatterns = [
    path('', views.move_history_view, name='moves'),
]

