from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator


class Candidature(models.Model):
    STATUTS = [
        ("en_attente", "En attente"),
        ("validee", "Validée"),
        ("rejetee", "Rejetée"),
    ]

    election = models.ForeignKey("elections.Election", on_delete=models.CASCADE)
    directeur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    nom = models.CharField(max_length=100)
    slogan = models.CharField(max_length=200, blank=True)
    logo = models.ImageField(upload_to="logos/", blank=True)
    membres = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUTS, default="en_attente")

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["election", "directeur"],
                name="un_directeur_par_election",
            )
        ]

    def __str__(self):
        return self.nom



class Programme(models.Model):
    STATUTS = [
        ("brouillon", "Brouillon"),
        ("soumis", "Soumis"),
        ("a_corriger", "À corriger"),
        ("valide", "Validé"),
    ]

    candidature = models.OneToOneField(Candidature, on_delete=models.CASCADE)
    resume = models.TextField()
    axes = models.TextField()
    mission = models.TextField(blank=True)
    valeurs = models.TextField(blank=True)
    projets = models.TextField(blank=True)
    deroule = models.TextField("Déroulé", blank=True)
    document_pdf = models.FileField(
        upload_to="programmes/",
        blank=True,
        validators=[FileExtensionValidator(["pdf"])],
    )
    statut = models.CharField(max_length=20, choices=STATUTS, default="brouillon")
    motif_correction = models.TextField(blank=True)

    def __str__(self):
        return f"Programme de {self.candidature.nom}"



class Question(models.Model):
    candidature = models.ForeignKey(Candidature, on_delete=models.CASCADE)
    texte = models.TextField(max_length=500)
    reponse = models.TextField(blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.texte[:50]