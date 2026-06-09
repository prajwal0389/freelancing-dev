from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from decimal import Decimal, InvalidOperation
from django.db import transaction
from .models import UserType, Wallet, WalletTransaction
from profiles.models import Profile

def home(request):
    """Home page view"""
    return render(request, 'users/home.html')

def register(request):
    """Register a new user"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Set user type
            user_type = request.POST.get('user_type')
            user_type_obj = UserType.objects.get(user=user)
            user_type_obj.user_type = user_type
            user_type_obj.save()

            # Log the user in
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)

            messages.success(request, f'Account created for {username}!')

            # Redirect to profile creation if freelancer
            if user_type == 'freelancer':
                return redirect('profiles:create_profile')
            return redirect('users:dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    """Login view"""
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('users:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    """Logout view"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('users:home')

@login_required
def dashboard(request):
    """User dashboard"""
    user_type = UserType.objects.get(user=request.user).user_type
    context = {
        'user_type': user_type,
    }

    # Add profile to context if user is a freelancer
    if user_type == 'freelancer':
        try:
            profile = Profile.objects.get(user=request.user)
            context['profile'] = profile
        except Profile.DoesNotExist:
            pass

    return render(request, 'users/dashboard.html', context)

@login_required
def wallet_view(request):
    """Freelancer wallet page with withdraw flow and transaction history."""
    user_type = UserType.objects.get(user=request.user).user_type
    if user_type != 'freelancer':
        messages.error(request, 'Only freelancers can access wallet.')
        return redirect('users:dashboard')

    wallet, _ = Wallet.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        amount_raw = request.POST.get('amount', '').strip()
        try:
            amount = Decimal(amount_raw)
        except InvalidOperation:
            messages.error(request, 'Enter a valid withdrawal amount.')
            return redirect('users:wallet')

        if amount <= 0:
            messages.error(request, 'Withdrawal amount must be greater than 0.')
            return redirect('users:wallet')

        if amount > wallet.balance:
            messages.error(request, 'Insufficient wallet balance.')
            return redirect('users:wallet')

        with transaction.atomic():
            wallet.balance -= amount
            wallet.save()
            WalletTransaction.objects.create(
                wallet=wallet,
                amount=amount,
                transaction_type='debit',
                description='Withdrawal from wallet',
            )

        messages.success(request, f'Withdrawal successful: ${amount:.2f}')
        return redirect('users:wallet')

    context = {
        'wallet': wallet,
        'transactions': wallet.transactions.all(),
    }
    return render(request, 'users/wallet.html', context)
