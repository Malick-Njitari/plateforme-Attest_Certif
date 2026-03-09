# Système de Gestion des Certificats Professionnels

Système de gestion centralisé pour la création, la vérification et la gestion des certificats professionnels au Cameroun.

## 🚀 Installation et Configuration

### 1. Prérequis
- Python 3.8+
- PostgreSQL (ou SQLite pour le développement)
- pip

### 2. Installation des dépendances
```bash
pip install -r requirements.txt
```

### 3. Configuration de la base de données

#### Option A: PostgreSQL (Production)
Modifiez `certifprojet/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'ministere_certifications',
        'USER': 'postgres',
        'PASSWORD': 'votre_mot_de_passe',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### Option B: SQLite (Développement)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### 4. Migrations de la base de données
```bash
python manage.py migrate
```

### 5. Créer le super administrateur
```bash
python create_superadmin.py
```

Cela créera un utilisateur avec les identifiants:
- **Nom d'utilisateur**: `supermalick`
- **Mot de passe**: `Bismilahi`
- **Rôle**: Administrateur

### 6. Lancer le serveur
```bash
python manage.py runserver
```

Accédez à l'application sur: `http://127.0.0.1:8000/`

## 📋 Système de Rôles et Permissions

### 1. **Administrateur (Admin)**
- ✅ Accès complet au système
- ✅ Gestion des utilisateurs (création, modification, suppression)
- ✅ Gestion des citoyens
- ✅ Gestion des formations
- ✅ Création de certificats
- ✅ Vérification des certificats
- ✅ Accès à l'interface d'administration Django

### 2. **Gestionnaire de Certificats**
- ✅ Gestion des citoyens
- ✅ Gestion des formations
- ✅ Création de certificats
- ✅ Vérification des certificats
- ❌ Gestion des utilisateurs
- ❌ Accès à l'interface d'administration

### 3. **Utilisateur Simple**
- ✅ Consultation des certificats
- ✅ Vérification des certificats
- ❌ Création de certificats
- ❌ Gestion des citoyens
- ❌ Gestion des formations

## 🔐 Flux de Connexion

1. **Page d'accueil** (`http://127.0.0.1:8000/`)
   - Présentation du système
   - Bouton "Se Connecter"
   - Bouton "Vérifier un Certificat"

2. **Page de connexion** (`http://127.0.0.1:8000/connexion/`)
   - Formulaire de connexion pour tous les utilisateurs
   - Redirection automatique selon le rôle

3. **Tableau de bord** (`http://127.0.0.1:8000/tableau-de-bord/`)
   - Affichage personnalisé selon le rôle
   - Actions rapides disponibles selon les permissions

## 👥 Gestion des Utilisateurs

### Créer un nouvel utilisateur (Admin uniquement)

1. Connectez-vous en tant qu'administrateur
2. Allez à **Gestion des utilisateurs** → **Créer utilisateur**
3. Remplissez le formulaire:
   - Nom d'utilisateur
   - Email
   - Prénom et Nom
   - Mot de passe
   - Rôle (Admin, Gestionnaire, Utilisateur)
   - Téléphone (optionnel)

4. Cliquez sur **Créer**

### Modifier un utilisateur (Admin uniquement)

1. Allez à **Gestion des utilisateurs**
2. Cliquez sur l'utilisateur à modifier
3. Modifiez les informations
4. Cliquez sur **Enregistrer**

### Supprimer un utilisateur (Admin uniquement)

1. Allez à **Gestion des utilisateurs**
2. Cliquez sur **Supprimer** pour l'utilisateur
3. Confirmez la suppression

## 📝 Gestion des Certificats

### Créer un certificat (Gestionnaire/Admin)

1. Allez à **Créer certificat**
2. Sélectionnez le citoyen
3. Sélectionnez la formation
4. Entrez les dates (début et fin)
5. Sélectionnez la décision (Admis/Échec)
6. Si Admis, sélectionnez la mention
7. Cliquez sur **Créer**

### Vérifier un certificat (Tous les utilisateurs)

1. Allez à **Vérifier certificat**
2. Entrez le numéro du certificat
3. Cliquez sur **Vérifier**

Ou utilisez le QR code généré sur l'attestation.

## 📊 Fonctionnalités Principales

### 1. Génération de Certificats PDF
- Design personnalisé avec les couleurs du drapeau camerounais
- Informations du citoyen
- Détails de la formation
- Décision et mention
- Numéro de certificat unique
- Espaces pour signatures

### 2. Génération d'Attestations
- Format A4 optimisé
- QR code de vérification
- Lien de vérification en ligne

### 3. Vérification des Certificats
- Par numéro de certificat
- Par QR code
- Affichage des détails du certificat

### 4. Gestion des Données
- Citoyens avec informations personnelles
- Formations avec détails
- Certificats avec historique complet

## 🛠️ Maintenance

### Sauvegarde de la base de données

#### PostgreSQL
```bash
pg_dump -U postgres ministere_certifications > backup.sql
```

#### SQLite
```bash
cp db.sqlite3 db.sqlite3.backup
```

### Restauration de la base de données

#### PostgreSQL
```bash
psql -U postgres ministere_certifications < backup.sql
```

#### SQLite
```bash
cp db.sqlite3.backup db.sqlite3
```

## 📞 Support

Pour toute question ou problème, contactez l'administrateur système.

## 📄 Licence

© 2024 Ministère de l'Emploi et de la Formation Professionnelle - République du Cameroun
