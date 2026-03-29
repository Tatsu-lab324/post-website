from django.urls import path
from .views import TopPageView, PostListView, PostCreateView, PostUpdateView, PostDeleteView

urlpatterns = [
    path("", TopPageView.as_view(), name="post-home"),
    path("list/", PostListView.as_view(), name="post-list"),
    path("create/", PostCreateView.as_view(), name="post-create"),
    path("update/<int:pk>/", PostUpdateView.as_view(), name="post-update"),
    path("delete/<int:pk>/", PostDeleteView.as_view(), name="post-delete"),
]
