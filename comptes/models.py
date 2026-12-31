from django.db import models
from django.contrib.auth.models import AbstractUser


class Utilisateur(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = 'admin', 'Administrateur'
        DIRECTEUR = 'directeur', 'Directeur de campagne'
        ETUDIANT = 'etudiant', 'Étudiant'

    matricule = models.CharField(
        max_length=30,
        unique=True
    )

    filiere = models.CharField(
        max_length=100,
        blank=True
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.ETUDIANT
    )

    doit_changer_mdp = models.BooleanField(
        default=False
    )

    REQUIRED_FIELDS = ['matricule', 'email']

    def __str__(self):
        return f"{self.matricule} - {self.get_full_name()}"