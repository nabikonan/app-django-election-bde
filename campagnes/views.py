from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import CandidatureForm
from .models import Candidature


@login_required(login_url="/admin/login/")  # temporary, until Adam's login page
def ma_candidature(request):
    candidature = Candidature.objects.filter(directeur=request.user).order_by("-id").first()
    form = None

    if candidature:
        form = CandidatureForm(request.POST or None, request.FILES or None, instance=candidature)
        if request.method == "POST" and form.is_valid():
            form.save()
            messages.success(request, "Fiche enregistrée.")
            return redirect("ma_candidature")

    return render(request, "campagnes/ma_candidature.html", {"form": form})