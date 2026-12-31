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


class ChangementMotDePasseTests(TestCase):

    def setUp(self):

        self.etudiant = Utilisateur.objects.create_user(
            username='TEST_MDP',
            matricule='TEST_MDP',
            role=Utilisateur.Role.ETUDIANT,
            password='Temporaire-Test-2026!'
        )

        self.etudiant.doit_changer_mdp = True
        self.etudiant.save()

        self.client.force_login(self.etudiant)

    def test_redirection_obligatoire(self):

        response = self.client.get(
            reverse('comptes:tableau_de_bord')
        )

        self.assertRedirects(
            response,
            reverse('comptes:changer_mdp')
        )

    def test_changement_mot_de_passe(self):

        response = self.client.post(
            reverse('comptes:changer_mdp'),
            {
                'old_password': 'Temporaire-Test-2026!',
                'new_password1': 'Nouveau-Test-2027!',
                'new_password2': 'Nouveau-Test-2027!'
            }
        )

        self.etudiant.refresh_from_db()

        self.assertFalse(self.etudiant.doit_changer_mdp)

        self.assertTrue(
            self.etudiant.check_password('Nouveau-Test-2027!')
        )

        self.assertRedirects(
            response,
            reverse('comptes:tableau_de_bord')
        )

    def test_refus_meme_mot_de_passe(self):

        response = self.client.post(
            reverse('comptes:changer_mdp'),
            {
                'old_password': 'Temporaire-Test-2026!',
                'new_password1': 'Temporaire-Test-2026!',
                'new_password2': 'Temporaire-Test-2026!'
            }
        )

        self.etudiant.refresh_from_db()

        self.assertEqual(response.status_code, 200)

        self.assertTrue(self.etudiant.doit_changer_mdp)

        self.assertIn(
            'new_password1',
            response.context['form'].errors
        )