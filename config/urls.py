from django.contrib import admin
from django.urls import path, include
from classifier.views import index
urlpatterns = [
path("admin/", admin.site.urls), 
path("api/", include("classifier.urls")), 
path("", index, name="index"),
]