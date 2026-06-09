from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Profile, Skill, Portfolio
from users.models import UserType
from django import forms

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['title', 'bio', 'skills', 'experience_level', 'hourly_rate', 'profile_picture', 'available_for_work']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'skills': forms.CheckboxSelectMultiple(),
        }

class PortfolioForm(forms.ModelForm):
    class Meta:
        model = Portfolio
        fields = ['title', 'description', 'image', 'url']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

def profile_list(request):
    """List all freelancer profiles"""
    profiles = Profile.objects.filter(available_for_work=True).order_by('-created_at')
    skills = Skill.objects.all()

    context = {
        'profiles': profiles,
        'skills': skills,
    }
    return render(request, 'profiles/profile_list.html', context)

def profile_detail(request, profile_id):
    """Display a specific profile"""
    profile = get_object_or_404(Profile, id=profile_id)
    portfolio_items = profile.portfolio_items.all()

    context = {
        'profile': profile,
        'portfolio_items': portfolio_items,
    }
    return render(request, 'profiles/profile_detail.html', context)

@login_required
def create_profile(request):
    """Create a new freelancer profile"""
    # Check if user is a freelancer
    user_type = UserType.objects.get(user=request.user).user_type
    if user_type != 'freelancer':
        messages.error(request, 'Only freelancers can create profiles.')
        return redirect('users:dashboard')

    # Check if profile already exists
    if Profile.objects.filter(user=request.user).exists():
        messages.info(request, 'You already have a profile.')
        return redirect('profiles:edit_profile')

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            form.save_m2m()  # Save many-to-many relationships
            messages.success(request, 'Your profile has been created!')
            return redirect('users:dashboard')
    else:
        form = ProfileForm()

    context = {
        'form': form,
        'skills': Skill.objects.all(),
    }
    return render(request, 'profiles/create_profile.html', context)

@login_required
def edit_profile(request):
    """Edit an existing freelancer profile"""
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        messages.error(request, 'You need to create a profile first.')
        return redirect('profiles:create_profile')

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('users:dashboard')
    else:
        form = ProfileForm(instance=profile)

    # Handle portfolio items
    portfolio_items = profile.portfolio_items.all()
    portfolio_form = PortfolioForm()

    if request.method == 'POST' and 'add_portfolio' in request.POST:
        portfolio_form = PortfolioForm(request.POST, request.FILES)
        if portfolio_form.is_valid():
            portfolio_item = portfolio_form.save(commit=False)
            portfolio_item.profile = profile
            portfolio_item.save()
            messages.success(request, 'Portfolio item added!')
            return redirect('profiles:edit_profile')

    context = {
        'form': form,
        'portfolio_form': portfolio_form,
        'portfolio_items': portfolio_items,
        'skills': Skill.objects.all(),
    }
    return render(request, 'profiles/edit_profile.html', context)

def search_profiles(request):
    """Search for profiles based on skills and other criteria"""
    query = request.GET.get('q', '')
    skill_ids = request.GET.getlist('skills')
    min_rate = request.GET.get('min_rate')
    max_rate = request.GET.get('max_rate')
    experience = request.GET.get('experience')

    profiles = Profile.objects.filter(available_for_work=True)

    # Filter by search query
    if query:
        profiles = profiles.filter(
            Q(title__icontains=query) |
            Q(bio__icontains=query) |
            Q(user__username__icontains=query)
        )

    # Filter by skills
    if skill_ids:
        profiles = profiles.filter(skills__id__in=skill_ids).distinct()

    # Filter by hourly rate
    if min_rate:
        profiles = profiles.filter(hourly_rate__gte=min_rate)
    if max_rate:
        profiles = profiles.filter(hourly_rate__lte=max_rate)

    # Filter by experience level
    if experience:
        profiles = profiles.filter(experience_level=experience)

    context = {
        'profiles': profiles,
        'skills': Skill.objects.all(),
        'query': query,
        'selected_skills': [int(id) for id in skill_ids],
        'min_rate': min_rate,
        'max_rate': max_rate,
        'experience': experience,
    }
    return render(request, 'profiles/search_results.html', context)
