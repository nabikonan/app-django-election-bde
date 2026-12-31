from django.urls import path
from . import views

app_name = 'comptes'

urlpatterns = [
    path('connexion/', views.connexion, name='connexion'),
    path('tableau-de-bord/', views.tableau_de_bord, name='tableau_de_bord'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    path('administration/', views.espace_admin, name='espace_admin'),
    path('import-etudiants/', views.import_etudiants, name='import_etudiants'),
    path('changer-mot-de-passe/', views.ChangerMotDePasseView.as_view(), name='changer_mdp'),
    path('gestion-mots-de-passe/', views.gestion_mdp, name='gestion_mdp'),
]