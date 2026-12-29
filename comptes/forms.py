from django import forms
from django.core.validators import FileExtensionValidator

from elections.models import Election


class ImportEtudiantsForm(forms.Form):

    election = forms.ModelChoiceField(
        queryset=Election.objects.filter(
            statut=Election.Statut.PREPARATION
        ),
        label="Élection",
        empty_label="Sélectionner une élection",
        widget=forms.Select(
            attrs={'class': 'form-select'}
        )
    )

    fichier = forms.FileField(
        label="Fichier des étudiants",
        validators=[
            FileExtensionValidator(
                allowed_extensions=['csv', 'xlsx']
            )
        ],
        widget=forms.FileInput(
            attrs={
                'class': 'form-control',
                'accept': '.csv,.xlsx'
            }
        )
    )