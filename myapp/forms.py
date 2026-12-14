
from django import forms

from .models import Post, Profile, Tag


class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        exclude = ["user"]

        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date"}
            ),

            "bio": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Tell us about yourself..."
                }
            ),
        }


class PostForm(forms.ModelForm):

    class Meta:
        model = Post

        fields = ["title", "content", "tags"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Enter post title"
                }
            ),

            "content": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Write your post here..."
                }
            ),

            "tags": forms.CheckboxSelectMultiple(),
        }


class TagForm(forms.ModelForm):

    class Meta:
        model = Tag

        fields = ["name"]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Enter tag name"
                }
            )
        }
