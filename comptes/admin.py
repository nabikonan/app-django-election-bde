from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Utilisateur


@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):

    list_display = (
        'matricule',
        'username',
        'first_name',
        'last_name',
        'email',
        'filiere',
        'role',
    )

    list_filter = ('role', 'filiere', 'is_active')

    search_fields = (
        'matricule',
        'username',
        'first_name',
        'last_name',
        'email',
    )

    fieldsets = UserAdmin.fieldsets + (
        ('Informations DIT', {
            'fields': ('matricule', 'filiere', 'role')
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations DIT', {
            'fields': ('matricule', 'filiere', 'role')
        }),
    )