from django.contrib import admin
from .models import Utilisateur, Citoyen, Formation, Certificat

@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'est_actif', 'date_creation')
    list_filter = ('role', 'est_actif', 'date_creation')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_creation',)
    readonly_fields = ('date_creation',)

@admin.register(Citoyen)
class CitoyenAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'numero_cni', 'date_naissance', 'sexe', 'telephone')
    list_filter = ('sexe', 'date_naissance')
    search_fields = ('nom', 'prenom', 'numero_cni')
    ordering = ('nom', 'prenom')

@admin.register(Formation)
class FormationAdmin(admin.ModelAdmin):
    list_display = ('titre', 'domaine', 'duree_heures', 'date_creation')
    list_filter = ('domaine', 'date_creation')
    search_fields = ('titre', 'domaine')
    ordering = ('-date_creation',)

@admin.register(Certificat)
class CertificatAdmin(admin.ModelAdmin):
    list_display = ('numero_certificat', 'citoyen', 'formation', 'date_obtention', 'decision', 'mention')
    list_filter = ('date_obtention', 'decision', 'mention', 'formation')
    search_fields = ('numero_certificat', 'citoyen__nom', 'citoyen__prenom')
    ordering = ('-date_obtention',)
    readonly_fields = ('genere_le',)
