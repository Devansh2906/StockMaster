from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('password-reset/', views.password_reset_request_view, name='password_reset'),
    path('password-reset/confirm/<str:email>/', views.password_reset_confirm_view, name='password_reset_confirm'),
    # Duplicate paths for /auth/ prefix
    path('auth/register/', views.register_view, name='register'),
    path('auth/login/', views.login_view, name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('auth/profile/', views.profile_view, name='profile'),
    path('auth/password-reset/', views.password_reset_request_view, name='password_reset'),
    path('auth/password-reset/confirm/<str:email>/', views.password_reset_confirm_view, name='password_reset_confirm'),
]

