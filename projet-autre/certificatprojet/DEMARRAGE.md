# 🚀 Guide de Démarrage Rapide

## Étape 1: Préparation

```bash
# Accédez au répertoire du projet
cd certificatprojet/certifprojet

# Vérifiez que Django fonctionne
python manage.py check
```

## Étape 2: Migrations de la base de données

```bash
# Appliquez les migrations
python manage.py migrate
```

## Étape 3: Créer le super administrateur

```bash
# Depuis le répertoire certificatprojet/certifprojet
python ../create_superadmin.py
```

Cela créera un utilisateur:
- **Nom d'utilisateur**: `supermalick`
- **Mot de passe**: `Bismilahi`
- **Rôle**: Administrateur

## Étape 4: Lancer le serveur

```bash
# Depuis le répertoire certificatprojet/certifprojet
python manage.py runserver
```

## Étape 5: Accéder à l'application

Ouvrez votre navigateur et allez à:
```
http://127.0.0.1:8000/
```

---

## 📋 Première utilisation

### 1. Connexion
- Cliquez sur **"Se Connecter"**
- Entrez: `supermalick` / `Bismilahi`

### 2. Créer un gestionnaire
- Menu → **Gestion des utilisateurs** → **Créer utilisateur**
- Remplissez le formulaire
- Sélectionnez le rôle: **Gestionnaire de Certificats**

### 3. Créer un citoyen (en tant que gestionnaire)
- Menu → **Ajouter un citoyen**
- Remplissez les informations

### 4. Créer une formation
- Menu → **Ajouter formation**
- Remplissez les détails

### 5. Créer un certificat
- Menu → **Créer certificat**
- Sélectionnez citoyen + formation
- Entrez les dates
- Cliquez sur **Créer**

### 6. Visualiser le certificat
- Menu → **Certificats**
- Cliquez sur **Voir**
- Le PDF s'affiche

---

## 🛑 Arrêter le serveur

Appuyez sur **Ctrl+C** dans le terminal

---

## ⚠️ Problèmes courants

### "ModuleNotFoundError: No module named 'django'"
```bash
pip install -r requirements.txt
```

### "psycopg2 error"
Utilisez SQLite pour le développement (voir README.md)

### "Port 8000 déjà utilisé"
```bash
python manage.py runserver 8001
```

---

## 📚 Documentation complète

Consultez:
- `README.md` - Configuration complète
- `GUIDE_UTILISATION.md` - Guide d'utilisation par rôle
