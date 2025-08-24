from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden, JsonResponse
from django.db.models import Q
from user_profiles.models import UserProfile
from posts.models import UserProfileSkill, Skill, Category, Rating
from .forms import AddProfileSkillForm, ReviewForm
import random
from .utils import update_user_average_rating


def get_skills(request):
    category_id = request.GET.get('category_id')
    skills = Skill.objects.filter(category_id=category_id).values('id', 'name')
    return JsonResponse(list(skills), safe=False)


def skill_search(request):
    if 'param' in request.GET:
        param = request.GET['param']
        query = Q(Q(name__icontains=param) | Q(category__icontains=param))
        skill_data = Skill.objects.filter(query)
    else:
        skill_data = Skill.objects.all()
    contex = {'skill_data': skill_data}
    return render(request, 'dj_skillswap_app/skill_search.html', contex)


@login_required
def post_create(request):
    skills = Skill.objects.all()
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if not profile.bio or not profile.firstname and profile.lastname:  # verify if fields needed are filled
        messages.info(
            request, "Complete seu perfil antes de adicionar habilidades.")
        # redirect to profile edit page
        return redirect('dj_skillswap_app:edit_profile')
    if request.method == "POST":
        skill_form = AddProfileSkillForm(data=request.POST, user=request.user)

        if skill_form.is_valid():
            skill = skill_form.save(commit=False)
            skill.profile = profile
            skill.save()
            # redirect to the list of posts
            return redirect('dj_skillswap_app:post_list')
        else:
            messages.error(
                request, "Error on saving skill. Please verify the form.")
            return redirect('dj_skillswap_app:post_create')
    else:
        skill_form = AddProfileSkillForm(user=request.user)
    return render(request, "dj_skillswap_app/create_update_post.html", {"post_form": skill_form, "skills": skills})


def post_list(request):
    EXCLUDED_FIELDS = ['id', 'created_at', 'updated_at', 'description']
    param = request.GET.get('param', '')
    category_id = request.GET.get('category', '')

    query = Q()
    if param:
        query &= Q(skill__name__icontains=param) | Q(
            skill__category__name__icontains=param) | Q(type__icontains=param)
    if category_id:
        query &= Q(skill__category_id=category_id)

    posts = UserProfileSkill.objects.filter(query)

    categories = Category.objects.all()
    fields = [
        field for field in UserProfileSkill._meta.fields
        if field.name not in EXCLUDED_FIELDS
    ]

    rows = []
    for post in posts:
        row = {
            'id': post.pk,
            'values': []
        }
        for field in fields:
            value = getattr(post, field.name)
            if field.is_relation and hasattr(value, 'pk'):
                value = str(value)
            elif isinstance(value, bool):
                value = "Active" if value else "Inactive"
            row['values'].append(value)
        rows.append(row)

    return render(request, 'posts/posts_list.html', context={
        'posts': posts,
        'categories': categories,
        'search_term': param,
        'selected_category': int(category_id) if category_id else None
    })


@login_required
def post_update(request, id):
    skill = get_object_or_404(UserProfileSkill, pk=id)

    if skill.profile.user != request.user:
        return HttpResponseForbidden("You are not allowed to edit this post.")

    if request.method == 'POST':
        form = AddProfileSkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully.")
            return redirect('posts:post_list')
        else:
            messages.error(
                request, "Error updating post. Please verify the form.")
    else:
        form = AddProfileSkillForm(instance=skill)
    return render(request, 'posts/create_update_post.html', {'post_form': form, 'post_data': skill})


def post_detail(request, id):
    post = get_object_or_404(UserProfileSkill, pk=id)
    recent_reviews = Rating.objects.filter(rating_receiver=post.profile).order_by('-id')[:3]



    return render(request, 'dj_skillswap_app/post_details.html', context={
        'post_data': post,
        'post_type': post.type,
        'post_what': "What am I offering?" if post.type == "Offer" else "What do I need?",
        "reviews": recent_reviews
    })


@login_required
def toggle_post_status(request, id):
    post = get_object_or_404(UserProfileSkill, id=id)

    if request.user != post.profile.user:
        messages.error(request, "You are not allowed to modify this post.")
        return redirect('dj_skillswap_app:post_list')

    post.status = not post.status
    post.save()
    messages.success(request, "Post deactivated successfully.")
    return redirect('dj_skillswap_app:post_list')

@login_required
def send_review(request, id):
    reviewed_profile = get_object_or_404(UserProfile, id=id)
    current_profile = get_object_or_404(UserProfile, user=request.user)
    print(reviewed_profile.average_rating)
    if request.method == "POST":
        review_form = ReviewForm(data=request.POST)

        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.rating_sender = current_profile
            review.rating_receiver = reviewed_profile
            review.save()
            messages.success(request, "Review submitted successfully!")
            return redirect("dj_skillswap_app:post_list")
        else:
            messages.error(request, "It happend an error while saving your review.")
    else:
        review_form = ReviewForm()
    
    return render(request, "dj_skillswap_app/send_review.html", {"review_form": review_form, "reviewed_profile": reviewed_profile})