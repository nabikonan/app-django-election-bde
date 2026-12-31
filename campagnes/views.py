from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import CandidatureForm, ProgrammeForm, QuestionForm
from .models import Candidature, Programme, Question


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


def detail_candidature(request, candidature_id):
    programme = get_object_or_404(
        Programme,
        candidature_id=candidature_id,
        statut="valide",
        candidature__statut="validee",
    )
    return render(request, "campagnes/detail_candidature.html", {"programme": programme})


@login_required(login_url="comptes:connexion")
def questions(request, candidature_id):
    candidature = get_object_or_404(Candidature, id=candidature_id, statut="validee")
    form = QuestionForm(request.POST or None)

    if request.method == "POST":
        if request.user.role != "etudiant":
            raise PermissionDenied
        if form.is_valid():
            question = form.save(commit=False)
            question.candidature = candidature
            question.save()
            messages.success(request, "Question envoyée anonymement.")
            return redirect("questions", candidature_id=candidature.id)

    reponses = Question.objects.filter(candidature=candidature).exclude(reponse="")
    return render(request, "campagnes/questions.html", {
        "candidature": candidature,
        "form": form,
        "reponses": reponses,
    })


@login_required(login_url="comptes:connexion")
def mes_questions(request):
    if request.user.role != "directeur":
        raise PermissionDenied

    liste = Question.objects.filter(candidature__directeur=request.user).order_by("-id")

    if request.method == "POST":
        question = get_object_or_404(liste, id=request.POST.get("question_id"))
        reponse = request.POST.get("reponse", "").strip()
        if reponse:
            question.reponse = reponse
            question.save()
            messages.success(request, "Réponse enregistrée.")
        else:
            messages.error(request, "La réponse ne peut pas être vide.")
        return redirect("mes_questions")

    return render(request, "campagnes/mes_questions.html", {"liste": liste})