# Guide d'Utilisation - Système de Gestion des Certificats

## 🎯 Accès au système

**URL**: `http://127.0.0.1:8000/`

### Identifiants par défaut (Super Admin)
- **Nom d'utilisateur**: `supermalick`
- **Mot de passe**: `Bismilahi`

---

## 👨‍💼 ADMINISTRATEUR

### Permissions
- ✅ Gestion complète des utilisateurs
- ✅ Gestion des citoyens
- ✅ Gestion des formations
- ✅ Création de certificats
- ✅ Accès à l'administration Django

### Créer un gestionnaire
1. Menu → **Gestion des utilisateurs** → **Créer utilisateur**
2. Remplissez le formulaire
3. Sélectionnez le rôle: **Gestionnaire de Certificats**
4. Cliquez sur **Créer**

---

## 👨‍💻 GESTIONNAIRE DE CERTIFICATS

### Permissions
- ✅ Gestion des citoyens
- ✅ Gestion des formations
- ✅ Création de certificats
- ✅ Vérification des certificats
- ❌ Gestion des utilisateurs

### Workflow principal
1. **Ajouter un citoyen** → Remplissez les informations personnelles
2. **Ajouter une formation** → Entrez les détails de la formation
3. **Créer un certificat** → Sélectionnez citoyen + formation + dates
4. **Visualiser** → Téléchargez ou imprimez le PDF

---

## 👤 UTILISATEUR SIMPLE

### Permissions
- ✅ Consultation des certificats
- ✅ Vérification des certificats
- ❌ Création de certificats

### Actions disponibles
- Consulter la liste des certificats
- Vérifier un certificat par numéro
- Vérifier via QR code

---

## 🔐 Sécurité

- Changez le mot de passe après la première connexion
- Utilisez des mots de passe forts
- Déconnectez-vous après chaque session
- Ne partagez pas vos identifiants

---

## 📞 Support

Contactez l'administrateur système pour toute assistance.
