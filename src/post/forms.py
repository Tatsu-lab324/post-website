from django import forms
from .models import Post


class PostModelForm(forms.ModelForm):

    class Meta:
        model = Post
        exclude = ["user"]

    def __init__(self, user=None, *args, **kwargs):
        for field_name, field in self.base_fields.items():
            if field_name == "public":
                continue
            field.widget.attrs["class"] = "form-control"

        self.user = user
        print(self.user)

        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        post_obj = super().save(commit=False)
        if self.user:
            post_obj.user = self.user
        if commit:
            post_obj.save()
        return post_obj
