from django.urls import path

from . import views

urlpatterns = [
    path("ma-candidature/", views.ma_candidature, name="ma_candidature"),
]