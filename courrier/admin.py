
from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Role, Utilisateur, TypeCourrier, CourrierEntrant, CourrierSortant, PieceJointe

# Customize admin site headers
admin.site.site_header = "📧 Administration Gestion Courrier"
admin.site.site_title = "Gestion Courrier Admin"
admin.site.index_title = "Tableau de bord - Gestion du Courrier"

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['nom_formatted', 'description_formatted', 'user_count']
    list_per_page = 20
    search_fields = ['nom', 'description']
    
    def nom_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 600; color: #667eea;">🏷️ {}</span>',
            obj.nom
        )
    nom_formatted.short_description = "Nom du rôle"
    
    def description_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-style: italic;">{}</span>',
            obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
        )
    description_formatted.short_description = "Description"
    
    def user_count(self, obj):
        count = obj.utilisateur_set.count()
        return format_html(
            '<span style="background: #e3f2fd; color: #1976d2; padding: 4px 8px; border-radius: 12px; font-size: 12px; font-weight: 600;">{} utilisateur{}</span>',
            count,
            's' if count != 1 else ''
        )
    user_count.short_description = "Utilisateurs"

@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ['username_formatted', 'nom_formatted', 'email_formatted', 'role_formatted', 'is_active_formatted', 'date_joined_formatted']
    list_filter = ['role', 'is_active', 'is_staff', 'date_joined']
    search_fields = ['username', 'nom', 'email']
    list_per_page = 25
    ordering = ['-date_joined']
    
    def username_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 600; color: #667eea;">👤 {}</span>',
            obj.username
        )
    username_formatted.short_description = "Nom d'utilisateur"
    
    def nom_formatted(self, obj):
        return format_html('<span style="font-weight: 500;">{}</span>', obj.nom)
    nom_formatted.short_description = "Nom complet"
    
    def email_formatted(self, obj):
        return format_html(
            '<a href="mailto:{}" style="color: #667eea; text-decoration: none;">📧 {}</a>',
            obj.email, obj.email
        )
    email_formatted.short_description = "Email"
    
    def role_formatted(self, obj):
        return format_html(
            '<span style="background: #e8f5e8; color: #2e7d32; padding: 4px 8px; border-radius: 8px; font-size: 12px; font-weight: 600;">{}</span>',
            obj.role.nom
        )
    role_formatted.short_description = "Rôle"
    
    def is_active_formatted(self, obj):
        if obj.is_active:
            return format_html(
                '<span style="background: #e8f5e8; color: #2e7d32; padding: 4px 8px; border-radius: 8px; font-size: 12px; font-weight: 600;">✅ Actif</span>'
            )
        return format_html(
            '<span style="background: #ffebee; color: #c62828; padding: 4px 8px; border-radius: 8px; font-size: 12px; font-weight: 600;">❌ Inactif</span>'
        )
    is_active_formatted.short_description = "Statut"
    
    def date_joined_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-size: 12px;">📅 {}</span>',
            obj.date_joined.strftime('%d/%m/%Y à %H:%M')
        )
    date_joined_formatted.short_description = "Date d'inscription"

@admin.register(TypeCourrier)
class TypeCourrierAdmin(admin.ModelAdmin):
    list_display = ['nom_formatted', 'description_formatted', 'courrier_count']
    search_fields = ['nom', 'description']
    list_per_page = 20
    
    def nom_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 600; color: #667eea;">📝 {}</span>',
            obj.nom
        )
    nom_formatted.short_description = "Type de courrier"
    
    def description_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-style: italic;">{}</span>',
            obj.description[:60] + '...' if len(obj.description) > 60 else obj.description
        )
    description_formatted.short_description = "Description"
    
    def courrier_count(self, obj):
        entrant_count = obj.courrierentrant_set.count()
        sortant_count = obj.courriersortant_set.count()
        total = entrant_count + sortant_count
        return format_html(
            '<span style="background: #e3f2fd; color: #1976d2; padding: 4px 8px; border-radius: 12px; font-size: 12px; font-weight: 600;">{} courrier{}</span>',
            total,
            's' if total != 1 else ''
        )
    courrier_count.short_description = "Nombre de courriers"

@admin.register(CourrierEntrant)
class CourrierEntrantAdmin(admin.ModelAdmin):
    list_display = ['numero_formatted', 'date_reception_formatted', 'expediteur_formatted', 'objet_formatted', 'type_formatted', 'statut_formatted', 'priorite_formatted', 'pieces_jointes_count']
    list_filter = ['statut', 'priorite', 'type_courrier', 'date_reception', 'cree_par']
    search_fields = ['numero_enregistrement', 'expediteur', 'objet', 'contact_expediteur']
    list_per_page = 25
    ordering = ['-date_reception', '-date_creation']
    date_hierarchy = 'date_reception'
    
    def numero_formatted(self, obj):
        url = reverse('admin:courrier_courrierentrant_change', args=[obj.pk])
        return format_html(
            '<a href="{}" style="font-weight: 600; color: #667eea; text-decoration: none;">📄 {}</a>',
            url, obj.numero_enregistrement
        )
    numero_formatted.short_description = "N° Enregistrement"
    
    def date_reception_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-size: 12px;">📅 {}</span>',
            obj.date_reception.strftime('%d/%m/%Y')
        )
    date_reception_formatted.short_description = "Date réception"
    
    def expediteur_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 500;">👤 {}</span>',
            obj.expediteur[:30] + '...' if len(obj.expediteur) > 30 else obj.expediteur
        )
    expediteur_formatted.short_description = "Expéditeur"
    
    def objet_formatted(self, obj):
        return format_html(
            '<span style="color: #333;">{}</span>',
            obj.objet[:40] + '...' if len(obj.objet) > 40 else obj.objet
        )
    objet_formatted.short_description = "Objet"
    
    def type_formatted(self, obj):
        return format_html(
            '<span style="background: #e3f2fd; color: #1976d2; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">{}</span>',
            obj.type_courrier.nom
        )
    type_formatted.short_description = "Type"
    
    def statut_formatted(self, obj):
        colors = {
            'En attente': '#ff9800',
            'En cours': '#2196f3',
            'Traité': '#4caf50',
            'Archivé': '#9e9e9e'
        }
        color = colors.get(obj.statut, '#666')
        return format_html(
            '<span style="background: {}20; color: {}; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">📊 {}</span>',
            color, color, obj.statut
        )
    statut_formatted.short_description = "Statut"
    
    def priorite_formatted(self, obj):
        colors = {
            'Haute': '#f44336',
            'Moyenne': '#ff9800',
            'Basse': '#4caf50'
        }
        color = colors.get(obj.priorite, '#666')
        icons = {
            'Haute': '🔴',
            'Moyenne': '🟡',
            'Basse': '🟢'
        }
        icon = icons.get(obj.priorite, '⚪')
        return format_html(
            '<span style="background: {}20; color: {}; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">{} {}</span>',
            color, color, icon, obj.priorite
        )
    priorite_formatted.short_description = "Priorité"
    
    def pieces_jointes_count(self, obj):
        count = obj.pieces_jointes.count()
        if count > 0:
            return format_html(
                '<span style="background: #e8f5e8; color: #2e7d32; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">📎 {}</span>',
                count
            )
        return format_html('<span style="color: #999;">-</span>')
    pieces_jointes_count.short_description = "Pièces jointes"

@admin.register(CourrierSortant)
class CourrierSortantAdmin(admin.ModelAdmin):
    list_display = ['numero_formatted', 'date_envoi_formatted', 'destinataire_formatted', 'objet_formatted', 'type_formatted', 'statut_formatted', 'pieces_jointes_count']
    list_filter = ['statut', 'type_courrier', 'date_envoi', 'cree_par']
    search_fields = ['numero_enregistrement', 'destinataire', 'objet', 'contact_destinataire']
    list_per_page = 25
    ordering = ['-date_envoi', '-date_creation']
    date_hierarchy = 'date_envoi'
    
    def numero_formatted(self, obj):
        url = reverse('admin:courrier_courriersortant_change', args=[obj.pk])
        return format_html(
            '<a href="{}" style="font-weight: 600; color: #667eea; text-decoration: none;">📄 {}</a>',
            url, obj.numero_enregistrement
        )
    numero_formatted.short_description = "N° Enregistrement"
    
    def date_envoi_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-size: 12px;">📅 {}</span>',
            obj.date_envoi.strftime('%d/%m/%Y')
        )
    date_envoi_formatted.short_description = "Date envoi"
    
    def destinataire_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 500;">👤 {}</span>',
            obj.destinataire[:30] + '...' if len(obj.destinataire) > 30 else obj.destinataire
        )
    destinataire_formatted.short_description = "Destinataire"
    
    def objet_formatted(self, obj):
        return format_html(
            '<span style="color: #333;">{}</span>',
            obj.objet[:40] + '...' if len(obj.objet) > 40 else obj.objet
        )
    objet_formatted.short_description = "Objet"
    
    def type_formatted(self, obj):
        return format_html(
            '<span style="background: #e3f2fd; color: #1976d2; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">{}</span>',
            obj.type_courrier.nom
        )
    type_formatted.short_description = "Type"
    
    def statut_formatted(self, obj):
        colors = {
            'Brouillon': '#ff9800',
            'Envoyé': '#4caf50',
            'Livré': '#2196f3',
            'Archivé': '#9e9e9e'
        }
        color = colors.get(obj.statut, '#666')
        return format_html(
            '<span style="background: {}20; color: {}; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">📊 {}</span>',
            color, color, obj.statut
        )
    statut_formatted.short_description = "Statut"
    
    def pieces_jointes_count(self, obj):
        count = obj.pieces_jointes.count()
        if count > 0:
            return format_html(
                '<span style="background: #e8f5e8; color: #2e7d32; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">📎 {}</span>',
                count
            )
        return format_html('<span style="color: #999;">-</span>')
    pieces_jointes_count.short_description = "Pièces jointes"

@admin.register(PieceJointe)
class PieceJointeAdmin(admin.ModelAdmin):
    list_display = ['nom_formatted', 'taille_formatted', 'date_upload_formatted', 'fichier_link']
    list_filter = ['date_upload']
    search_fields = ['nom_original']
    list_per_page = 30
    ordering = ['-date_upload']
    
    def nom_formatted(self, obj):
        return format_html(
            '<span style="font-weight: 600; color: #667eea;">📎 {}</span>',
            obj.nom_original or obj.fichier.name
        )
    nom_formatted.short_description = "Nom du fichier"
    
    def taille_formatted(self, obj):
        if obj.taille:
            if obj.taille < 1024:
                size_str = f"{obj.taille} B"
            elif obj.taille < 1024*1024:
                size_str = f"{obj.taille/1024:.1f} KB"
            else:
                size_str = f"{obj.taille/(1024*1024):.1f} MB"
            
            return format_html(
                '<span style="background: #e3f2fd; color: #1976d2; padding: 3px 6px; border-radius: 6px; font-size: 11px; font-weight: 600;">{}</span>',
                size_str
            )
        return '-'
    taille_formatted.short_description = "Taille"
    
    def date_upload_formatted(self, obj):
        return format_html(
            '<span style="color: #666; font-size: 12px;">📅 {}</span>',
            obj.date_upload.strftime('%d/%m/%Y à %H:%M')
        )
    date_upload_formatted.short_description = "Date d'upload"
    
    def fichier_link(self, obj):
        if obj.fichier:
            return format_html(
                '<a href="{}" target="_blank" style="background: #4caf50; color: white; padding: 4px 8px; border-radius: 4px; text-decoration: none; font-size: 11px; font-weight: 600;">📥 Télécharger</a>',
                obj.fichier.url
            )
        return '-'
    fichier_link.short_description = "Fichier"
