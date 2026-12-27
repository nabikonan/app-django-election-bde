from django.contrib import admin

from .models import Election, InscriptionElectorale


@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):

    list_display = (
        'titre',
        'annee_universitaire',
        'debut_vote',
        'fin_vote',
        'statut',
        'resultats_publies',
    )

    list_filter = ('statut', 'resultats_publies')

    search_fields = ('titre', 'annee_universitaire')


@admin.register(InscriptionElectorale)
class InscriptionElectoraleAdmin(admin.ModelAdmin):

    list_display = (
        'utilisateur',
        'election',
        'a_vote',
    )

    list_filter = ('election', 'a_vote')

    search_fields = (
        'utilisateur__matricule',
        'utilisateur__first_name',
        'utilisateur__last_name',
    )

    readonly_fields = ('a_vote',)