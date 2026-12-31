from django import forms
from django.core.validators import FileExtensionValidator

from elections.models import Election

from django.contrib.auth.forms import PasswordChangeForm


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

class ChangerMotDePasseForm(PasswordChangeForm):

    def clean_new_password1(self):

        nouveau_mdp = self.cleaned_data.get('new_password1')

        if self.user.check_password(nouveau_mdp):
            raise forms.ValidationError(
                "Le nouveau mot de passe doit être différent "
                "de l'ancien."
            )

        return nouveau_mdp