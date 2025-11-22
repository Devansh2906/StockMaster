from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import (
    UserRegistrationForm, 
    UserLoginForm, 
    PasswordResetRequestForm, 
    PasswordResetConfirmForm
)
from .models import UserProfile


def register_view(request):
    """Simple user registration - just store the user"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            # Create user
            user = form.save(commit=False)
            user.username = form.cleaned_data['email']  # Use email as username
            user.email = form.cleaned_data['email']
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            user.is_active = True
            user.save()
            
            # Update profile
            profile = user.profile
            profile.phone = form.cleaned_data.get('phone', '')
            profile.role = form.cleaned_data['role']
            profile.save()
            
            messages.success(request, f'Account created successfully! Welcome {user.get_full_name()}. You can now login.')
            return redirect('accounts:login')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})




def login_view(request):
    """User login view with role-based authentication"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            role = form.cleaned_data.get('role')
            remember_me = form.cleaned_data.get('remember_me', False)
            
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                # Check role if specified
                if role:
                    try:
                        profile = user.profile
                        if profile.role != role:
                            messages.error(request, f'You do not have permission to login as {dict(UserProfile.ROLE_CHOICES)[role]}.')
                            return render(request, 'accounts/login.html', {'form': form})
                    except UserProfile.DoesNotExist:
                        messages.error(request, 'User profile not found.')
                        return render(request, 'accounts/login.html', {'form': form})
                
                # Login user
                login(request, user)
                
                # Set session expiry
                if not remember_me:
                    request.session.set_expiry(0)  # Session expires when browser closes
                else:
                    request.session.set_expiry(1209600)  # 2 weeks
                
                messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
                
                # Redirect to dashboard
                next_url = request.GET.get('next', 'dashboard:index')
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid email or password.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


def password_reset_request_view(request):
    """Password reset request - simplified"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            # For now, just redirect to confirm page
            # In production, you'd send a reset link via email
            messages.info(request, 'Password reset instructions would be sent to your email.')
            return redirect('accounts:password_reset_confirm', email=email)
    else:
        form = PasswordResetRequestForm()
    
    return render(request, 'accounts/password_reset.html', {'form': form})


def password_reset_confirm_view(request, email=None):
    """Password reset confirmation - simplified"""
    if request.user.is_authenticated:
        return redirect('/')
    
    if request.method == 'POST':
        form = PasswordResetConfirmForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                messages.success(request, 'Your password has been reset successfully. You can now login with your new password.')
                return redirect('accounts:login')
            except Exception as e:
                messages.error(request, f'Error resetting password: {str(e)}')
    else:
        initial = {'email': email} if email else {}
        form = PasswordResetConfirmForm(initial=initial)
    
    return render(request, 'accounts/password_reset_confirm.html', {'form': form, 'email': email})




def landing_view(request):
    """Landing page"""
    if request.user.is_authenticated:
        return redirect('dashboard:index')
    return render(request, 'accounts/landing.html')


def logout_view(request):
    """User logout"""
    from django.contrib.auth import logout
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('accounts:login')


@login_required
def profile_view(request):
    """User profile view"""
    return render(request, 'accounts/profile.html', {'user': request.user})
