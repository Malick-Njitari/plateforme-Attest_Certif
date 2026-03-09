# 🔓 Activation des Utilisateurs

## Problème

Les gestionnaires créés par le super admin ne peuvent pas se connecter car ils ne sont pas actifs.

## Solution

### Option 1: Activer tous les utilisateurs inactifs (Recommandé)

```bash
cd certificatprojet/certifprojet
python ../activate_users.py
```

Cela activera automatiquement tous les utilisateurs inactifs.

### Option 2: Activer via l'interface d'administration Django

1. Connectez-vous en tant que `supermalick`
2. Allez à `http://127.0.0.1:8000/admin/`
3. Cliquez sur **Utilisateurs**
4. Sélectionnez l'utilisateur à activer
5. Cochez la case **Est actif**
6. Cliquez sur **Enregistrer**

### Option 3: Activer via le shell Django

```bash
cd certificatprojet/certifprojet
python manage.py shell
```

Puis dans le shell:

```python
from certifprojet_app.models import Utilisateur

# Activer un utilisateur spécifique
user = Utilisateur.objects.get(username='gestionnaire1')
user.est_actif = True
user.save()

# Ou activer tous les utilisateurs inactifs
Utilisateur.objects.filter(est_actif=False).update(est_actif=True)

# Vérifier
Utilisateur.objects.all().values('username', 'est_actif')
```

## Correction Permanente

À partir de maintenant, tous les nouveaux utilisateurs créés seront **automatiquement actifs** par défaut.

## Vérification

Pour vérifier que les utilisateurs sont actifs:

```bash
python manage.py shell
```

```python
from certifprojet_app.models import Utilisateur

# Lister tous les utilisateurs et leur statut
for user in Utilisateur.objects.all():
    print(f"{user.username}: {'Actif' if user.est_actif else 'Inactif'} ({user.get_role_display()})")
```

## Flux de Connexion

Après activation, les gestionnaires peuvent se connecter:

1. Allez à `http://127.0.0.1:8000/`
2. Cliquez sur **Se Connecter**
3. Entrez leurs identifiants
4. Accédez au tableau de bord avec leurs permissions

## Permissions des Gestionnaires

Une fois connectés, les gestionnaires peuvent:

✅ Ajouter des citoyens
✅ Ajouter des formations
✅ Créer des certificats
✅ Vérifier des certificats
✅ Consulter les listes

❌ Gérer les utilisateurs
❌ Accéder à l'administration Django
