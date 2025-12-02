from django.contrib import admin
from django.urls import path

import my_app
from . import views
from .my_views import category_views

urlpatterns = [
    path("", views.home, name="home"),
    path("find_by_id/<id>",views.find_by_id,name="find_by_id"),

    path("content",views.content),

    path("category/index",category_views.index),

    path("category/show",category_views.show),

    path("category/create",category_views.create),

    path("category/delete/<id>", category_views.delete),

    path("category/edit/<id>", category_views.edit),

    path("category/update/<id>", category_views.update),
]