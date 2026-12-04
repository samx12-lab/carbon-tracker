from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="root"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("home/", views.home, name="home"),
    path("individual/", views.individual, name="individual"),
]
