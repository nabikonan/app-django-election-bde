from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .decorators import admin_required
import csv
from io import TextIOWrapper
from zipfile import BadZipFile

from django.core.exceptions import ValidationError
from openpyxl.utils.exceptions import InvalidFileException

from .forms import ImportEtudiantsForm
from .services import lire_csv, lire_excel, importer_etudiants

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


@login_required(login_url='comptes:connexion')
def tableau_de_bord(request):
    return render(request, 'comptes/tableau_de_bord.html')


@require_POST
def deconnexion(request):
    logout(request)
    return redirect('comptes:connexion')


@admin_required
def espace_admin(request):
    return render(request, 'comptes/espace_admin.html')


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