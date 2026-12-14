
from django.urls import path

from . import views


urlpatterns = [

    path("", views.home, name="home"),

    # Users
    path("users/", views.user_list, name="user_list"),

    path(
        "users/<int:user_id>/profile/new/",
        views.profile_create,
        name="profile_create"
    ),

    path(
        "profiles/<int:pk>/",
        views.profile_detail,
        name="profile_detail"
    ),

    path(
        "profiles/<int:pk>/edit/",
        views.profile_update,
        name="profile_update"
    ),

    path(
        "profiles/<int:pk>/delete/",
        views.profile_delete,
        name="profile_delete"
    ),

    # Posts
    path("posts/", views.post_list, name="post_list"),

    path(
        "users/<int:user_id>/posts/",
        views.user_posts,
        name="user_posts"
    ),

    path(
        "users/<int:user_id>/posts/new/",
        views.post_create,
        name="post_create"
    ),

    path(
        "posts/<int:pk>/",
        views.post_detail,
        name="post_detail"
    ),

    path(
        "posts/<int:pk>/edit/",
        views.post_update,
        name="post_update"
    ),

    path(
        "posts/<int:pk>/delete/",
        views.post_delete,
        name="post_delete"
    ),

    # Tags
    path("tags/", views.tag_list, name="tag_list"),

    path(
        "tags/add/",
        views.tag_create,
        name="tag_create"
    ),

    path(
        "tags/<int:pk>/",
        views.tag_detail,
        name="tag_detail"
    ),

]
