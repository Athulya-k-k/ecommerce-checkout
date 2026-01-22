from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, CheckoutForm
from .models import Checkout


def register_view(request):
    """
    Handle user registration
    """
    if request.user.is_authenticated:
        return redirect('checkout')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            
            login(request, user)
            messages.success(request, f'Account created successfully for {username}!')
            return redirect('checkout')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """
    Handle user login
    """
    if request.user.is_authenticated:
        return redirect('checkout')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            
            next_url = request.GET.get('next', 'checkout')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')


def logout_view(request):
    """
    Handle user logout
    """
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required(login_url='login')
def checkout_view(request):
    """
    Handle checkout form submission (protected route - requires login)
    """
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            checkout = form.save(commit=False)
            checkout.user = request.user
            checkout.save()
            
            messages.success(request, 'Checkout completed successfully!')
            return redirect('checkout_success', checkout_id=checkout.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CheckoutForm()
    
    context = {
        'form': form,
        # No API key needed for OpenStreetMap!
    }
    return render(request, 'accounts/checkout.html', context)


@login_required(login_url='login')
def checkout_success_view(request, checkout_id):
    """
    Display checkout success page
    """
    try:
        checkout = Checkout.objects.get(id=checkout_id, user=request.user)
        context = {
            'checkout': checkout,
        }
        return render(request, 'accounts/checkout_success.html', context)
    except Checkout.DoesNotExist:
        messages.error(request, 'Checkout not found.')
        return redirect('checkout')