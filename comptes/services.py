import csv

from elections.models import InscriptionElectorale
from django.core.exceptions import ValidationError
from .models import Utilisateur
from django.db import transaction
from django.core.validators import validate_email
from openpyxl import load_workbook
import secrets


def lire_csv(fichier):
    lecteur = csv.DictReader(fichier)
    return list(lecteur)


def lire_excel(fichier):

    classeur = load_workbook(
        fichier,
        read_only=True,
        data_only=True
    )

    try:
        feuille = classeur.active

        lignes = feuille.iter_rows(values_only=True)

        entetes = next(lignes, None)

        if not entetes:
            raise ValidationError("Le fichier Excel est vide.")

        entetes = [
            str(colonne).strip().lower()
            if colonne is not None else ''
            for colonne in entetes
        ]

        if '' in entetes or len(entetes) != len(set(entetes)):
            raise ValidationError(
                "Les noms des colonnes sont vides ou en double."
            )

        etudiants = []

        for ligne in lignes:

            valeurs = [
                str(valeur).strip()
                if valeur is not None else ''
                for valeur in ligne
            ]

            etudiant = dict(zip(entetes, valeurs))

            etudiants.append(etudiant)

        return etudiants

    finally:
        classeur.close()


def obtenir_etudiant(donnees):

    matricule = donnees['matricule'].strip()

    etudiant = Utilisateur.objects.filter(
        matricule=matricule
    ).first()

    if etudiant is not None:

        if etudiant.role != Utilisateur.Role.ETUDIANT:
            raise ValidationError(
                f"Le matricule {matricule} appartient à un autre rôle."
            )

        return etudiant, False

    etudiant = Utilisateur.objects.create_user(
        username=matricule,
        matricule=matricule,
        first_name=donnees['prenom'].strip(),
        last_name=donnees['nom'].strip(),
        email=donnees['email'].strip(),
        filiere=donnees['filiere'].strip(),
        role=Utilisateur.Role.ETUDIANT,
        password=None
    )

    return etudiant, True


def inscrire_etudiant(etudiant, election):

    inscription, creee = InscriptionElectorale.objects.get_or_create(
        utilisateur=etudiant,
        election=election
    )

    return inscription, creee


def valider_etudiant(donnees):

    champs_obligatoires = [
        'matricule',
        'prenom',
        'nom',
        'email',
        'filiere'
    ]

    for champ in champs_obligatoires:
        valeur = donnees.get(champ)

        if not valeur or not valeur.strip():
            raise ValidationError(
                f"Le champ {champ} est obligatoire."
            )

    validate_email(donnees['email'].strip())


@transaction.atomic
def importer_etudiants(etudiants, election):

    comptes_crees = 0
    inscriptions_creees = 0
    deja_inscrits = 0

    if not etudiants:
        raise ValidationError("Le fichier est vide.")

    for numero, donnees in enumerate(etudiants, start=2):

        try:
            valider_etudiant(donnees)

            etudiant, compte_cree = obtenir_etudiant(donnees)

            inscription, inscription_creee = inscrire_etudiant(
                etudiant, election
            )

            if compte_cree:
                comptes_crees += 1

            if inscription_creee:
                inscriptions_creees += 1
            else:
                deja_inscrits += 1

        except ValidationError as erreur:
            raise ValidationError(
                f"Ligne {numero} : {' '.join(erreur.messages)}"
            ) from erreur

    return {
        'comptes_crees': comptes_crees,
        'inscriptions_creees': inscriptions_creees,
        'deja_inscrits': deja_inscrits
    }


def generer_mot_de_passe_temporaire(etudiant):

    if etudiant.role != Utilisateur.Role.ETUDIANT:
        raise ValidationError(
            "Ce compte n'est pas un compte étudiant."
        )

    if etudiant.has_usable_password():
        raise ValidationError(
            "Cet étudiant possède déjà un mot de passe."
        )

    mot_de_passe = secrets.token_urlsafe(12)

    etudiant.set_password(mot_de_passe)
    etudiant.doit_changer_mdp = True

    etudiant.save(
        update_fields=['password', 'doit_changer_mdp']
    )

    return mot_de_passe