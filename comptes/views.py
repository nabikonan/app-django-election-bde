from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .decorators import admin_required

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