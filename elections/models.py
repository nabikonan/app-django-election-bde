from django.conf import settings
from django.db import models


class Election(models.Model):

    class Statut(models.TextChoices):
        PREPARATION = 'preparation', 'En préparation'
        CAMPAGNE = 'campagne', 'Campagne'
        OUVERTE = 'ouverte', 'Vote ouvert'
        CLOTUREE = 'cloturee', 'Vote clôturé'

    titre = models.CharField(max_length=150)

    annee_universitaire = models.CharField(max_length=9)

    debut_campagne = models.DateTimeField()

    fin_campagne = models.DateTimeField()

    debut_vote = models.DateTimeField()

    fin_vote = models.DateTimeField()

    statut = models.CharField(
        max_length=20,
        choices=Statut.choices,
        default=Statut.PREPARATION
    )

    resultats_publies = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.titre} - {self.annee_universitaire}"


class InscriptionElectorale(models.Model):

    utilisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='inscriptions_electorales'
    )

    election = models.ForeignKey(
        Election,
        on_delete=models.PROTECT,
        related_name='inscriptions'
    )

    a_vote = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['utilisateur', 'election'],
                name='unique_inscription_utilisateur_election'
            )
        ]

    def __str__(self):
        return f"{self.utilisateur} - {self.election}"