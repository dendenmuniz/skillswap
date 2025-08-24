from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import CustomLoginView
from user_profiles.views import register

app_name = 'authentication'

urlpatterns = [
    path("signup/", register, name="signup"),
    path("login/", CustomLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(template_name="authentication/logout.html"), name="logout"),
]