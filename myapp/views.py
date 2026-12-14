
from django.contrib.auth.models import User

from django.db.models import Q

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from .models import Post, Profile, Tag

from .forms import PostForm, ProfileForm, TagForm


# HOME PAGE

def home(request):

    context = {
        "total_users": User.objects.count(),

        "total_posts": Post.objects.count(),

        "total_tags": Tag.objects.count(),

        "recent_posts": Post.objects.select_related(
            "author"
        ).prefetch_related("tags")[:5],

        "tags": Tag.objects.all(),
    }

    return render(request, "myapp/home.html", context)


# DISPLAY ALL USERS

def user_list(request):

    users = User.objects.select_related(
        "profile"
    ).order_by("username")

    return render(
        request,
        "myapp/user_list.html",
        {"users": users}
    )


# CREATE PROFILE

def profile_create(request, user_id):

    user = get_object_or_404(User, pk=user_id)

    if hasattr(user, "profile"):
        return redirect(
            "profile_detail",
            pk=user.profile.pk
        )

    if request.method == "POST":

        form = ProfileForm(request.POST)

        if form.is_valid():

            profile = form.save(commit=False)

            profile.user = user

            profile.save()

            return redirect(
                "profile_detail",
                pk=profile.pk
            )

    else:
        form = ProfileForm()

    return render(
        request,
        "myapp/profile_form.html",
        {
            "form": form,
            "action": "Create",
            "owner": user
        }
    )


# DISPLAY PROFILE

def profile_detail(request, pk):

    profile = get_object_or_404(Profile, pk=pk)

    return render(
        request,
        "myapp/profile_detail.html",
        {"profile": profile}
    )


# UPDATE PROFILE

def profile_update(request, pk):

    profile = get_object_or_404(Profile, pk=pk)

    if request.method == "POST":

        form = ProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect(
                "profile_detail",
                pk=profile.pk
            )

    else:

        form = ProfileForm(instance=profile)

    return render(
        request,
        "myapp/profile_form.html",
        {
            "form": form,
            "action": "Update",
            "owner": profile.user
        }
    )


# DELETE PROFILE

def profile_delete(request, pk):

    profile = get_object_or_404(Profile, pk=pk)

    if request.method == "POST":

        profile.delete()

        return redirect("user_list")

    return render(
        request,
        "myapp/profile_delete.html",
        {"profile": profile}
    )


# DISPLAY ALL POSTS AND SEARCH POSTS

def post_list(request):

    query = request.GET.get("q", "")

    posts = Post.objects.select_related(
        "author"
    ).prefetch_related("tags")

    if query:

        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    return render(
        request,
        "myapp/post_list.html",
        {
            "posts": posts,
            "query": query
        }
    )


# DISPLAY POSTS BY A PARTICULAR USER

def user_posts(request, user_id):

    author = get_object_or_404(User, pk=user_id)

    posts = author.posts.all()

    return render(
        request,
        "myapp/user_posts.html",
        {
            "author": author,
            "posts": posts
        }
    )


# DISPLAY ONE POST

def post_detail(request, pk):

    post = get_object_or_404(Post, pk=pk)

    return render(
        request,
        "myapp/post_detail.html",
        {"post": post}
    )


# CREATE POST

def post_create(request, user_id):

    author = get_object_or_404(User, pk=user_id)

    if request.method == "POST":

        form = PostForm(request.POST)

        if form.is_valid():

            post = form.save(commit=False)

            post.author = author

            post.save()

            form.save_m2m()

            return redirect(
                "post_detail",
                pk=post.pk
            )

    else:

        form = PostForm()

    return render(
        request,
        "myapp/post_form.html",
        {
            "form": form,
            "action": "Write",
            "author": author
        }
    )


# UPDATE POST

def post_update(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":

        form = PostForm(
            request.POST,
            instance=post
        )

        if form.is_valid():

            form.save()

            return redirect(
                "post_detail",
                pk=post.pk
            )

    else:

        form = PostForm(instance=post)

    return render(
        request,
        "myapp/post_form.html",
        {
            "form": form,
            "action": "Update",
            "author": post.author
        }
    )


# DELETE POST

def post_delete(request, pk):

    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":

        author_id = post.author.pk

        post.delete()

        return redirect(
            "user_posts",
            user_id=author_id
        )

    return render(
        request,
        "myapp/post_delete.html",
        {"post": post}
    )


# DISPLAY TAGS

def tag_list(request):

    tags = Tag.objects.all()

    return render(
        request,
        "myapp/tag_list.html",
        {"tags": tags}
    )


# CREATE TAG

def tag_create(request):

    if request.method == "POST":

        form = TagForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("tag_list")

    else:

        form = TagForm()

    return render(
        request,
        "myapp/tag_form.html",
        {"form": form}
    )


# DISPLAY POSTS UNDER A PARTICULAR TAG

def tag_detail(request, pk):

    tag = get_object_or_404(Tag, pk=pk)

    posts = tag.posts.select_related("author")

    return render(
        request,
        "myapp/tag_detail.html",
        {
            "tag": tag,
            "posts": posts
        }
    )
