from django.urls import path
from . import views

urlpatterns = [
    # Authentification
    path('', views.page_connexion, name='page_connexion'),
    path('connexion/', views.page_connexion, name='page_connexion'),
    path('deconnexion/', views.deconnexion, name='deconnexion'),
    
    # Tableau de bord
    path('tableau-de-bord/', views.tableau_de_bord, name='tableau_de_bord'),
    
    # Gestion des utilisateurs
    path('utilisateurs/', views.liste_utilisateurs, name='liste_utilisateurs'),
    path('utilisateurs/creer/', views.creer_utilisateur, name='creer_utilisateur'),
    path('utilisateurs/<int:utilisateur_id>/modifier/', views.modifier_utilisateur, name='modifier_utilisateur'),
    path('utilisateurs/<int:utilisateur_id>/supprimer/', views.supprimer_utilisateur, name='supprimer_utilisateur'),
    
    # Gestion des citoyens
    path('citoyens/', views.liste_citoyens, name='liste_citoyens'),
    path('citoyens/ajouter/', views.ajouter_citoyen, name='ajouter_citoyen'),
    
    # Gestion des formations
    path('formations/', views.liste_formations, name='liste_formations'),
    path('formations/ajouter/', views.ajouter_formation, name='ajouter_formation'),
    
    # Gestion des certificats
    path('certificats/', views.liste_certificats, name='liste_certificats'),
    path('certificats/creer/', views.creer_certificat, name='creer_certificat'),
    path('certificats/<uuid:certificat_id>/generer/', views.generer_certificat, name='generer_certificat'),
    path('certificats/<uuid:certificat_id>/attestation/', views.generer_attestation, name='generer_attestation'),
    path('certificats/<uuid:certificat_id>/attestation-pdf/', views.telecharger_attestation, name='telecharger_attestation'),
    path('certificats/<uuid:certificat_id>/visualiser/', views.visualiser_certificat, name='visualiser_certificat'),
    path('certificats/<uuid:certificat_id>/supprimer/', views.supprimer_certificat, name='supprimer_certificat'),
    
    # Vérification
    path('verifier/', views.verifier_certificat, name='verifier_certificat'),
    
    # Import de certificats
    path('importer/', views.importer_certificats, name='importer_certificats'),
]
