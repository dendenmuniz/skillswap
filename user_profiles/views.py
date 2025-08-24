from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from .models import UserProfile
from posts.models import Category, Rating, UserProfileSkill
from django.contrib.auth.decorators import login_required
from .forms import UserProfileForm, UserRegisterForm

import random
from posts.utils import update_user_average_rating

@login_required
def edit_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            if form.has_changed():
                form.save()
                messages.success(request, "✅ Your profile was updated successfully.")
            else:
                messages.info(request, "ℹ️ No changes detected.")
            return redirect('profiles:view_profile')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'user_profiles/profile_edit.html', {'form': form})



@login_required
def view_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    categories = Category.objects.all()
    selected_category = request.GET.get('category')
    user_posts = UserProfileSkill.objects.filter(profile=profile)
    reviews = Rating.objects.filter(rating_receiver=profile).order_by('-id')[:4]
    if selected_category:
        user_posts = user_posts.filter(skill__category_id=selected_category)

    return render(request, 'user_profiles/profile_view.html', {
        'profile': profile,
        'user_posts': user_posts,
        'categories': categories,
        'selected_category': int(selected_category) if selected_category else None,
        'reviews': reviews
    })


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.get_or_create(user=user)
            login(request, user)
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('dj_skillswap_app:edit_profile')
    else:
        form = UserRegisterForm()
    return render(request, 'dj_skillswap_app/register.html', {'form': form})
