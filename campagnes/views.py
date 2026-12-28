from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.core.exceptions import PermissionDenied

from .forms import CandidatureForm, ProgrammeForm
from .models import Candidature, Programme


@login_required(login_url="comptes:connexion")
def ma_candidature(request):
    if request.user.role != "directeur":
        raise PermissionDenied
    candidature = Candidature.objects.filter(directeur=request.user).order_by("-id").first()
    form = None

    if candidature:
        form = CandidatureForm(request.POST or None, request.FILES or None, instance=candidature)
        if request.method == "POST" and form.is_valid():
            form.save()
            messages.success(request, "Fiche enregistrée.")
            return redirect("ma_candidature")

    return render(request, "campagnes/ma_candidature.html", {"form": form})



@login_required(login_url="comptes:connexion")
def mon_programme(request):
    if request.user.role != "directeur":
        raise PermissionDenied
    candidature = Candidature.objects.filter(directeur=request.user).order_by("-id").first()
    if not candidature:
        return redirect("ma_candidature")

    programme = Programme.objects.filter(candidature=candidature).first()
    if not programme:
        programme = Programme(candidature=candidature)

    modifiable = (
        programme.statut in ["brouillon", "a_corriger"]
        and timezone.now() < candidature.election.debut_vote
    )

    form = ProgrammeForm(request.POST or None, request.FILES or None, instance=programme)
    if request.method == "POST" and modifiable and form.is_valid():
        programme = form.save(commit=False)
        if "soumettre" in request.POST:
            programme.statut = "soumis"
        programme.save()
        messages.success(request, "Programme enregistré.")
        return redirect("mon_programme")

    return render(request, "campagnes/mon_programme.html", {
        "form": form,
        "programme": programme,
        "modifiable": modifiable,
    })

def liste_candidatures(request):
    programmes = Programme.objects.filter(statut="valide", candidature__statut="validee")
    return render(request, "campagnes/liste_candidatures.html", {"programmes": programmes})