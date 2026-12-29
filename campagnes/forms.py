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
        fields = ["resume", "axes", "document_pdf"]
        widgets = {
            "resume": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "axes": forms.Textarea(attrs={"class": "form-control", "rows": 6}),
            "document_pdf": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }



class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["texte"]
        widgets = {
            "texte": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }