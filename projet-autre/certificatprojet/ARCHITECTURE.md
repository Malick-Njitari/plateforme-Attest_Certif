# 🏗️ Architecture du Système

## Vue d'ensemble

```
┌─────────────────────────────────────────────────────────────┐
│                    UTILISATEUR FINAL                         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
        ┌────────────────────────────────────┐
        │   http://127.0.0.1:8000/           │
        │   Page d'accueil (accueil.html)    │
        └────────────────────────────────────┘
                         │
                    ┌────┴────┐
                    ▼         ▼
            ┌──────────────┐  ┌──────────────┐
            │ Se Connecter │  │ Vérifier     │
            │              │  │ Certificat   │
            └──────┬───────┘  └──────────────┘
                   │
                   ▼
        ┌────────────────────────────────────┐
        │   Connexion (connexion.html)       │
        │   Authentification Django          │
        └────────────────────────────────────┘
                   │
                   ▼
        ┌────────────────────────────────────┐
        │   Tableau de bord personnalisé     │
        │   (tableau_de_bord.html)           │
        │   Selon le rôle de l'utilisateur   │
        └────────────────────────────────────┘
                   │
        ┌──────────┼──────────┐
        ▼          ▼          ▼
    ┌────────┐ ┌────────┐ ┌────────┐
    │ Admin  │ │Manager │ │Utilisateur
    │        │ │        │ │
    └────────┘ └────────┘ └────────┘
```

## Structure des fichiers

```
certificatprojet/
├── certifprojet/                          # Répertoire principal Django
│   ├── certifprojet/                      # Configuration Django
│   │   ├── settings.py                    # Configuration
│   │   ├── urls.py                        # Routes principales
│   │   ├── wsgi.py                        # WSGI
│   │   └── asgi.py                        # ASGI
│   │
│   ├── certifprojet_app/                  # Application principale
│   │   ├── models.py                      # Modèles de données
│   │   ├── views.py                       # Vues (contrôleurs)
│   │   ├── urls.py                        # Routes de l'app
│   │   ├── admin.py                       # Admin Django
│   │   ├── apps.py                        # Configuration app
│   │   │
│   │   ├── templates/certifprojet_app/    # Templates HTML
│   │   │   ├── accueil.html               # Page d'accueil
│   │   │   ├── connexion.html             # Page de connexion
│   │   │   ├── base.html                  # Template de base
│   │   │   ├── tableau_de_bord.html       # Tableau de bord
│   │   │   ├── liste_utilisateurs.html    # Liste utilisateurs
│   │   │   ├── creer_utilisateur.html     # Créer utilisateur
│   │   │   ├── liste_citoyens.html        # Liste citoyens
│   │   │   ├── ajouter_citoyen.html       # Ajouter citoyen
│   │   │   ├── liste_certificats.html     # Liste certificats
│   │   │   ├── creer_certificat.html      # Créer certificat
│   │   │   └── verifier_certificat.html   # Vérifier certificat
│   │   │
│   │   ├── migrations/                    # Migrations BD
│   │   │   └── 0001_initial.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── manage.py                          # Gestionnaire Django
│   ├── db.sqlite3                         # Base de données (dev)
│   └── media/                             # Fichiers uploadés
│       └── certificats/                   # PDFs générés
│
├── create_superadmin.py                   # Script création super admin
├── requirements.txt                       # Dépendances Python
├── README.md                              # Documentation complète
├── GUIDE_UTILISATION.md                   # Guide d'utilisation
├── DEMARRAGE.md                           # Guide de démarrage
├── ARCHITECTURE.md                        # Ce fichier
└── RESUME_MODIFICATIONS.md                # Résumé des modifications
```

## Modèles de données

```
┌─────────────────────────────────────────────────────────────┐
│                      Utilisateur                             │
├─────────────────────────────────────────────────────────────┤
│ • id (PK)                                                    │
│ • username (unique)                                          │
│ • email                                                      │
│ • first_name, last_name                                      │
│ • role (admin, gestionnaire, utilisateur)                    │
│ • telephone                                                  │
│ • est_actif (boolean)                                        │
│ • date_creation                                              │
│ • cree_par (FK: Utilisateur)                                 │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                       Citoyen                                │
├─────────────────────────────────────────────────────────────┤
│ • id (UUID, PK)                                              │
│ • nom                                                        │
│ • prenom                                                     │
│ • date_naissance                                             │
│ • lieu_naissance                                             │
│ • sexe (M/F)                                                 │
│ • numero_cni (unique)                                        │
│ • telephone                                                  │
│ • email                                                      │
│ • adresse                                                    │
│ • date_creation                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                      Formation                               │
├─────────────────────────────────────────────────────────────┤
│ • id (UUID, PK)                                              │
│ • titre                                                      │
│ • description                                                │
│ • duree_heures                                               │
│ • domaine                                                    │
│ • type_certification (CQP/DQP)                               │
│ • decision                                                   │
│ • date_creation                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                     Certificat                               │
├─────────────────────────────────────────────────────────────┤
│ • id (UUID, PK)                                              │
│ • numero_certificat (unique)                                 │
│ • citoyen (FK: Citoyen)                                      │
│ • formation (FK: Formation)                                  │
│ • date_debut                                                 │
│ • date_fin                                                   │
│ • date_obtention                                             │
│ • decision (Admis/Échec)                                     │
│ • mention (Satisfaisant/Bien/Très Bien)                      │
│ • genere_le (timestamp)                                      │
└─────────────────────────────────────────────────────────────┘
```

## Flux d'authentification

```
1. Utilisateur accède à http://127.0.0.1:8000/
   ↓
2. Vérification: Est-il authentifié?
   ├─ OUI → Redirection vers tableau_de_bord
   └─ NON → Affichage de accueil.html
   ↓
3. Clic sur "Se Connecter"
   ↓
4. Affichage de connexion.html
   ↓
5. Soumission du formulaire
   ↓
6. Authentification Django
   ├─ Succès → Création de session
   │          → Redirection vers tableau_de_bord
   └─ Échec → Affichage du message d'erreur
   ↓
7. Tableau de bord personnalisé selon le rôle
```

## Flux de création de certificat

```
1. Gestionnaire clique sur "Créer certificat"
   ↓
2. Affichage du formulaire creer_certificat.html
   ├─ Liste des citoyens
   ├─ Liste des formations
   ├─ Champs de dates
   ├─ Sélection de la décision
   └─ Sélection de la mention (si Admis)
   ↓
3. Soumission du formulaire
   ↓
4. Validation des données
   ├─ Vérification des dates
   ├─ Vérification de la mention
   └─ Génération du numéro unique
   ↓
5. Création du certificat en BD
   ↓
6. Redirection vers liste_certificats
   ↓
7. Gestionnaire peut visualiser/télécharger le PDF
```

## Système de permissions

```
┌──────────────────────────────────────────────────────────────┐
│                    ADMINISTRATEUR                             │
├──────────────────────────────────────────────────────────────┤
│ • Créer/Modifier/Supprimer utilisateurs                      │
│ • Accès complet à toutes les fonctionnalités                 │
│ • Accès à l'interface d'administration Django                │
│ • Gestion des citoyens, formations, certificats              │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                  GESTIONNAIRE                                 │
├──────────────────────────────────────────────────────────────┤
│ • Créer/Modifier citoyens                                    │
│ • Créer/Modifier formations                                  │
│ • Créer certificats                                          │
│ • Vérifier certificats                                       │
│ • Consulter listes                                           │
│ ✗ Pas d'accès à la gestion des utilisateurs                  │
│ ✗ Pas d'accès à l'administration Django                      │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                    UTILISATEUR                                │
├──────────────────────────────────────────────────────────────┤
│ • Consulter les certificats                                  │
│ • Vérifier les certificats                                   │
│ ✗ Pas de création de certificats                             │
│ ✗ Pas de gestion des citoyens                                │
│ ✗ Pas de gestion des formations                              │
│ ✗ Pas de gestion des utilisateurs                            │
└──────────────────────────────────────────────────────────────┘
```

## Technologie utilisée

- **Framework**: Django 6.0
- **Base de données**: PostgreSQL (production) / SQLite (développement)
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **PDF**: ReportLab
- **QR Code**: qrcode
- **Images**: Pillow
- **Serveur**: Django development server (développement)

## Déploiement

Pour la production:
1. Utiliser PostgreSQL
2. Configurer HTTPS/SSL
3. Utiliser Gunicorn + Nginx
4. Configurer les variables d'environnement
5. Mettre en place les sauvegardes
6. Configurer les logs
