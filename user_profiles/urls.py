from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import edit_profile, view_profile, register

app_name = 'profiles'

urlpatterns = [
    path('signup/', register, name='signup'),
    path('edit/<int:user_id>/', edit_profile, name='edit_profile'),
    path('view/<int:user_id>/', view_profile, name='view_profile'),
]