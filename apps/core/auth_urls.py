from django.urls import path
from django.contrib.auth import views as auth_views
from . import auth_views as custom_auth

urlpatterns = [
    path('login/',  custom_auth.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('senha/',  auth_views.PasswordChangeView.as_view(
        template_name='auth/password_change.html',
        success_url='/'), name='password_change'),
]
