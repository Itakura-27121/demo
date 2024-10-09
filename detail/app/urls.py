from django.urls import path, re_path
from rest_framework import routers
from .views import *


router = routers.DefaultRouter()

urlpatterns = [
    path('', GetTestAPI.as_view()),

    re_path(r'^get/', GetTestAPI.as_view()),

    path("details/", AllDetailAPI.as_view()),

    path("details/<str:pk>", DetailAPI.as_view()),
]
