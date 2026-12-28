from django.contrib import admin

from .models import Candidature, Programme, Question


class CandidatureAdmin(admin.ModelAdmin):
    list_display = ["nom", "election", "directeur", "statut"]
    list_editable = ["statut"]
    list_filter = ["election", "statut"]


class ProgrammeAdmin(admin.ModelAdmin):
    list_display = ["candidature", "statut"]
    list_editable = ["statut"]
    list_filter = ["statut"]


admin.site.register(Candidature, CandidatureAdmin)
admin.site.register(Programme, ProgrammeAdmin)

admin.site.register(Question)