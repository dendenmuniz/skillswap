from django.contrib.auth.views import LoginView
from user_profiles.models import UserProfile
from django.urls import reverse




class CustomLoginView(LoginView):
    template_name = 'authentication/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user

        # SAFELY get or create the profile
        profile, created = UserProfile.objects.get_or_create(user=user)

        if not hasattr(profile, 'is_complete') or not profile.is_complete():
            return reverse('profiles:edit_profile')

        return reverse('profiles:view_profile')
