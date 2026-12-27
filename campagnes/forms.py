from django import forms

from .models import Candidature


class CandidatureForm(forms.ModelForm):
    class Meta:
        model = Candidature
        fields = ["nom", "slogan", "logo", "membres"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "form-control"}),
            "slogan": forms.TextInput(attrs={"class": "form-control"}),
            "logo": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "membres": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }