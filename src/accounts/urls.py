from django.urls import path, include
from django.contrib.auth import views as auth_views
from .views import CustomPasswordChangeView
urlpatterns = [
    path("password/change/", CustomPasswordChangeView.as_view(), name="account_change_password"),
]