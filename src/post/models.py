from django.db import models
from django.contrib.auth import get_user_model


class Post(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, blank=False)
    title = models.CharField(
        max_length=254,
        help_text="ポストのタイトルです。",
        verbose_name="ポストタイトル",
    )
    content = models.TextField(help_text="ポスト本文です。", verbose_name="ポスト本文")
    public = models.BooleanField(default=False, verbose_name="公開する")
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "ポスト"
        verbose_name_plural = "ポスト一覧"

    def __str__(self):
        return self.title
