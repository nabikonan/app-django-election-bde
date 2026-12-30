from django.urls import path

from . import views

urlpatterns = [
    path("ma-candidature/", views.ma_candidature, name="ma_candidature"),
    path("mon-programme/", views.mon_programme, name="mon_programme"),
    path("", views.liste_candidatures, name="liste_candidatures"),
path("<int:candidature_id>/questions/", views.questions, name="questions"),
    path("mes-questions/", views.mes_questions, name="mes_questions"),
    path("<int:candidature_id>/", views.detail_candidature, name="detail_candidature"),
]