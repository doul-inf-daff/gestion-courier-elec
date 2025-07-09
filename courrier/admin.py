
from django.contrib import admin
from .models import Role, Utilisateur, TypeCourrier, CourrierEntrant, CourrierSortant

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['nom', 'description']

@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ['username', 'nom', 'email', 'role']
    list_filter = ['role']

@admin.register(TypeCourrier)
class TypeCourrierAdmin(admin.ModelAdmin):
    list_display = ['nom', 'description']

@admin.register(CourrierEntrant)
class CourrierEntrantAdmin(admin.ModelAdmin):
    list_display = ['numero_enregistrement', 'date_reception', 'expediteur', 'objet', 'statut']
    list_filter = ['statut', 'priorite', 'type_courrier', 'date_reception']
    search_fields = ['numero_enregistrement', 'expediteur', 'objet']

@admin.register(CourrierSortant)
class CourrierSortantAdmin(admin.ModelAdmin):
    list_display = ['numero_enregistrement', 'date_envoi', 'destinataire', 'objet', 'statut']
    list_filter = ['statut', 'type_courrier', 'date_envoi']
    search_fields = ['numero_enregistrement', 'destinataire', 'objet']
