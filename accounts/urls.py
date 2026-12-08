from django.urls import path
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html"
        ),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="login"),
        name="logout",
    ),
    path("register/", views.register, name="register"),
    path("setup/", views.business_setup, name="business_setup"),
    path("settings/", views.business_settings, name="business_settings"),
    path("team/", views.team, name="team"),
    path("switch/", views.switch_business, name="switch_business"),
]