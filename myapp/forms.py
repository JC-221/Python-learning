from django import forms

from .models import Post, Profile, Tag


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ["user"]


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ["author"]
        fields = ["title", "content", "tags"]
        widgets = {
            "tags": forms.CheckboxSelectMultiple,
        }

class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ["name"]
