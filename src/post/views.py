from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q

from .models import Post
from .forms import PostModelForm


class OwnerOnly(UserPassesTestMixin):
    def test_func(self):
        post_instance = self.get_object()
        return post_instance.user == self.request.user

    def handle_no_permission(self):
        return redirect("post-list")


class TopPageView(TemplateView):
    template_name = "post/home.html"


class PostListView(LoginRequiredMixin, ListView):
    template_name = "post/post-list.html"
    model = Post
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user

        return Post.objects.filter(Q(public=True) | Q(user=user))


class PostCreateView(LoginRequiredMixin, CreateView):
    template_name = "post/post-create.html"
    form_class = PostModelForm
    success_url = reverse_lazy("post-list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs


class PostUpdateView(OwnerOnly, UpdateView):
    template_name = "post/post-update.html"
    model = Post
    form_class = PostModelForm
    success_url = reverse_lazy("post-list")


class PostDeleteView(OwnerOnly, DeleteView):
    template_name = "post/post-delete.html"
    model = Post
    success_url = reverse_lazy("post-list")
