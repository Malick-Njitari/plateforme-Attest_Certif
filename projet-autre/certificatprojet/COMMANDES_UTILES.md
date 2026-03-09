# 📋 Commandes Utiles

## Démarrage et arrêt

```bash
# Lancer le serveur de développement
python manage.py runserver

# Lancer sur un port différent
python manage.py runserver 8001

# Lancer sur une adresse IP spécifique
python manage.py runserver 0.0.0.0:8000
```

## Gestion de la base de données

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Afficher l'état des migrations
python manage.py showmigrations

# Revenir à une migration précédente
python manage.py migrate app_name 0001

# Supprimer la base de données et recommencer
python manage.py flush
```

## Gestion des utilisateurs

```bash
# Créer un super utilisateur (interactif)
python manage.py createsuperuser

# Créer le super admin automatiquement
python ../create_superadmin.py

# Changer le mot de passe d'un utilisateur
python manage.py changepassword username
```

## Vérification et validation

```bash
# Vérifier la configuration Django
python manage.py check

# Vérifier les migrations
python manage.py makemigrations --dry-run

# Vérifier les dépendances
pip check
```

## Shell Django

```bash
# Accéder au shell Django
python manage.py shell

# Exemples dans le shell:
from certifprojet_app.models import Utilisateur, Citoyen, Formation, Certificat

# Lister tous les utilisateurs
Utilisateur.objects.all()

# Créer un utilisateur
user = Utilisateur.objects.create_user(
    username='test',
    email='test@example.com',
    password='password123',
    role='gestionnaire'
)

# Lister tous les certificats
Certificat.objects.all()

# Filtrer les certificats
Certificat.objects.filter(decision='Admis')

# Compter les certificats
Certificat.objects.count()
```

## Administration Django

```bash
# Accéder à l'interface d'administration
# URL: http://127.0.0.1:8000/admin/
# Identifiants: supermalick / Bismilahi
```

## Collecte des fichiers statiques

```bash
# Collecter les fichiers statiques (production)
python manage.py collectstatic

# Collecter sans confirmation
python manage.py collectstatic --noinput
```

## Tests

```bash
# Lancer tous les tests
python manage.py test

# Lancer les tests d'une app
python manage.py test certifprojet_app

# Lancer un test spécifique
python manage.py test certifprojet_app.tests.TestNom

# Lancer avec verbosité
python manage.py test --verbosity=2
```

## Gestion des dépendances

```bash
# Installer les dépendances
pip install -r requirements.txt

# Mettre à jour les dépendances
pip install --upgrade -r requirements.txt

# Générer le fichier requirements.txt
pip freeze > requirements.txt

# Vérifier les dépendances obsolètes
pip list --outdated
```

## Sauvegarde et restauration

```bash
# Sauvegarder la base de données (PostgreSQL)
pg_dump -U postgres ministere_certifications > backup.sql

# Restaurer la base de données (PostgreSQL)
psql -U postgres ministere_certifications < backup.sql

# Sauvegarder la base de données (SQLite)
cp db.sqlite3 db.sqlite3.backup

# Restaurer la base de données (SQLite)
cp db.sqlite3.backup db.sqlite3
```

## Nettoyage

```bash
# Supprimer les fichiers compilés Python
find . -type f -name '*.pyc' -delete
find . -type d -name '__pycache__' -delete

# Supprimer les fichiers temporaires
rm -rf .pytest_cache
rm -rf .coverage

# Nettoyer les migrations (attention!)
python manage.py migrate app_name zero
```

## Débogage

```bash
# Activer le mode debug (dans settings.py)
DEBUG = True

# Afficher les requêtes SQL
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as context:
    # Votre code ici
    pass

print(context.captured_queries)
```

## Commandes personnalisées

```bash
# Créer une commande personnalisée
python manage.py create_superadmin

# Lister les commandes disponibles
python manage.py help

# Aide sur une commande spécifique
python manage.py help migrate
```

## Environnement de production

```bash
# Collecter les fichiers statiques
python manage.py collectstatic --noinput

# Vérifier la configuration de production
python manage.py check --deploy

# Lancer avec Gunicorn
gunicorn certifprojet.wsgi:application --bind 0.0.0.0:8000

# Lancer avec Gunicorn (workers multiples)
gunicorn certifprojet.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

## Logs et monitoring

```bash
# Afficher les logs Django
tail -f logs/django.log

# Afficher les erreurs
grep ERROR logs/django.log

# Afficher les avertissements
grep WARNING logs/django.log
```

## Utiles pour le développement

```bash
# Installer les outils de développement
pip install django-debug-toolbar
pip install django-extensions

# Utiliser le shell amélioré
python manage.py shell_plus

# Générer un diagramme des modèles
python manage.py graph_models -a -o models.png
```
