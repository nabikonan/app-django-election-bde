from django import forms

from .models import Candidature, Programme, Question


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


class ProgrammeForm(forms.ModelForm):
    class Meta:
        model = Programme
        fields = ["resume", "mission", "valeurs", "axes", "projets", "deroule", "document_pdf"]
        widgets = {
            "resume": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "mission": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "valeurs": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "axes": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
            "projets": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "deroule": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "document_pdf": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["texte"]
        widgets = {
            "texte": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }