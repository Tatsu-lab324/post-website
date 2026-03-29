from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from allauth.account.views import PasswordChangeView

class CustomPasswordChangeView(PasswordChangeView):
    success_url = reverse_lazy("post-home")

class Login(LoginView):
    template_name = "accounts/login.html"

def logout_view(request):
    pass


def profile_view(request):
    pass