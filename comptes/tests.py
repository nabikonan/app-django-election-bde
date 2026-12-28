from django.test import TestCase
from django.urls import reverse
from .models import Utilisateur


class EspaceAdminTests(TestCase):

    def setUp(self):

        self.etudiant = Utilisateur.objects.create_user(
            username='ETU_TEST',
            matricule='ETU_TEST',
            role=Utilisateur.Role.ETUDIANT
        )

        self.directeur = Utilisateur.objects.create_user(
            username='DIR_TEST',
            matricule='DIR_TEST',
            role=Utilisateur.Role.DIRECTEUR
        )

        self.admin = Utilisateur.objects.create_user(
            username='ADMIN_TEST',
            matricule='ADMIN_TEST',
            role=Utilisateur.Role.ADMIN
        )

        self.url = reverse('comptes:espace_admin')

    def test_visiteur_anonyme(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 302)

    def test_etudiant_refuse(self):
        self.client.force_login(self.etudiant)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 403)

    def test_directeur_refuse(self):
        self.client.force_login(self.directeur)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 403)

    def test_admin_autorise(self):
        self.client.force_login(self.admin)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)