from django.urls import path

from .views import (get_skills, skill_search, post_create, post_list, post_detail, 
                    post_update, send_review, toggle_post_status)

app_name = 'posts'

urlpatterns = [
    path("", post_list, name="post_list"),
    path("add/", post_create, name="post_create"),
    path("details/<int:id>/", post_detail, name="post_details"),
    path("details/<int:id>/edit/", post_update, name="post_update"),
    path("details/<int:id>/toggle-status/", toggle_post_status, name="toggle_post_status"),
    path("skills/search/", skill_search, name="skill_search"),
    path("get-skills/", get_skills, name="get_skills"),
    path("send_review/<int:id>/", send_review, name="send_review"),
]
