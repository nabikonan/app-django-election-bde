import csv
from io import TextIOWrapper
from zipfile import BadZipFile

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from django.core.exceptions import ValidationError
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from openpyxl.utils.exceptions import InvalidFileException

from .decorators import admin_required
from .forms import ImportEtudiantsForm, ChangerMotDePasseForm
from .models import Utilisateur
from .services import (
    lire_csv,
    lire_excel,
    importer_etudiants,
    generer_mot_de_passe_temporaire,
)


# Connexion des utilisateurs
def connexion(request):

    if request.user.is_authenticated:
        return redirect('comptes:tableau_de_bord')

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        utilisateur = authenticate(
            request,
            username=username,
            password=password
        )

        if utilisateur is not None:
            login(request, utilisateur)
            return redirect('comptes:tableau_de_bord')

        return render(request, 'comptes/connexion.html', {
            'erreur': 'Identifiant ou mot de passe incorrect.'
        })

    return render(request, 'comptes/connexion.html')


# Tableau de bord
@login_required(login_url='comptes:connexion')
def tableau_de_bord(request):
    return render(request, 'comptes/tableau_de_bord.html')


# Déconnexion
@require_POST
def deconnexion(request):
    logout(request)
    return redirect('comptes:connexion')


# Espace administrateur
@admin_required
def espace_admin(request):
    return render(request, 'comptes/espace_admin.html')


# Importation des étudiants CSV et Excel
@admin_required
def import_etudiants(request):

    resultat = None

    if request.method == 'POST':

        formulaire = ImportEtudiantsForm(
            request.POST,
            request.FILES
        )

        if formulaire.is_valid():

            election = formulaire.cleaned_data['election']
            fichier = formulaire.cleaned_data['fichier']

            try:
                if fichier.name.lower().endswith('.csv'):

                    fichier_texte = TextIOWrapper(
                        fichier.file,
                        encoding='utf-8-sig',
                        newline=''
                    )

                    etudiants = lire_csv(fichier_texte)

                else:
                    etudiants = lire_excel(fichier)

                resultat = importer_etudiants(
                    etudiants,
                    election
                )

                formulaire = ImportEtudiantsForm()

            except ValidationError as erreur:
                formulaire.add_error(None, erreur)

            except (
                UnicodeDecodeError,
                csv.Error,
                BadZipFile,
                InvalidFileException
            ):
                formulaire.add_error(
                    'fichier',
                    "Le fichier est illisible ou son format est incorrect."
                )

    else:
        formulaire = ImportEtudiantsForm()

    return render(request, 'comptes/import_etudiants.html', {
        'formulaire': formulaire,
        'resultat': resultat
    })


# Changement du mot de passe
class ChangerMotDePasseView(PasswordChangeView):

    form_class = ChangerMotDePasseForm
    template_name = 'comptes/changer_mdp.html'
    success_url = reverse_lazy('comptes:tableau_de_bord')
    login_url = reverse_lazy('comptes:connexion')

    @transaction.atomic
    def form_valid(self, form):

        reponse = super().form_valid(form)

        utilisateur = self.request.user
        utilisateur.doit_changer_mdp = False
        utilisateur.save(update_fields=['doit_changer_mdp'])

        messages.success(
            self.request,
            "Votre mot de passe a été modifié avec succès."
        )

        return reponse


# Génération des mots de passe temporaires
@never_cache
@admin_required
def gestion_mdp(request):

    mot_de_passe = None
    beneficiaire = None
    erreur = None

    if request.method == 'POST':

        try:
            with transaction.atomic():

                beneficiaire = get_object_or_404(
                    Utilisateur.objects.select_for_update(),
                    matricule=request.POST.get('matricule'),
                    role=Utilisateur.Role.ETUDIANT,
                    is_active=True
                )

                mot_de_passe = generer_mot_de_passe_temporaire(
                    beneficiaire
                )

        except ValidationError as e:
            erreur = e.messages[0]

    etudiants = Utilisateur.objects.filter(
        role=Utilisateur.Role.ETUDIANT,
        is_active=True
    ).order_by('matricule')

    sans_mdp = [
        etudiant for etudiant in etudiants
        if not etudiant.has_usable_password()
    ]

    return render(request, 'comptes/gestion_mdp.html', {
        'etudiants': sans_mdp,
        'mot_de_passe': mot_de_passe,
        'beneficiaire': beneficiaire,
        'erreur': erreur
    })