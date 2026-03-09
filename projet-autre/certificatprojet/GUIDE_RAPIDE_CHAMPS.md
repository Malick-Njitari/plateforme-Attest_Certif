# ⚡ Guide Rapide - Champs Session, Niveau, Spécialité

## 🎯 Résumé en 30 Secondes

Les trois nouveaux champs sont maintenant affichés dans les attestations et certificats:

- **Session**: Période de formation (ex: "Janvier 2025")
- **Niveau**: Catégorie professionnelle (ex: "5ème-6ème")
- **Spécialité**: Domaine d'expertise (ex: "Électricité Générale")

---

## 📋 Où Voir les Champs

### Attestation
```
Lieu de Naissance: YAOUNDÉ
Spécialité: ÉLECTRICITÉ GÉNÉRALE
Classification Professionnelle: 5ème-6ème Catégorie
```

### Certificat
```
Lieu de Naissance: YAOUNDÉ
Spécialité: ÉLECTRICITÉ GÉNÉRALE
Classification Professionnelle: 5ème-6ème Catégorie
```

---

## 🔧 Comment Remplir les Champs

### Création Manuelle
1. Allez à "Créer Certificat"
2. Remplissez les champs optionnels:
   - Session (ex: "Janvier 2025")
   - Niveau (ex: "5ème-6ème")
   - Spécialité (ex: "Électricité Générale")
3. Cliquez sur "Créer"

### Import Excel
1. Allez à "Importer Certificats"
2. Utilisez le fichier `exemple_import_certificats.xlsx`
3. Remplissez les colonnes:
   - Session
   - Niveau
   - Specialité
4. Cliquez sur "Importer"

---

## 📊 Valeurs par Défaut

Si vous ne remplissez pas les champs:

| Champ | Valeur par Défaut |
|-------|-------------------|
| **Session** | Dérivée de la date d'obtention (ex: "January 2025") |
| **Niveau** | "5ème-6ème" |
| **Spécialité** | Titre de la formation |

---

## 🧪 Test Rapide

### Étape 1: Créer un Certificat
```
1. Allez à http://127.0.0.1:8000/certificats/creer/
2. Remplissez tous les champs
3. Cliquez sur "Créer"
```

### Étape 2: Générer l'Attestation
```
1. Cliquez sur "Générer Attestation"
2. Vérifiez que les 3 champs s'affichent
```

### Étape 3: Vérifier les Données
```
✅ Session: Affichée
✅ Niveau: Affichée
✅ Spécialité: Affichée
```

---

## 📝 Format des Données

### Session
- Format: "Mois Année" (ex: "Janvier 2025")
- Affichage: Automatique depuis la date d'obtention
- Personnalisé: Vous pouvez entrer n'importe quel texte

### Niveau
- Format: Texte libre (ex: "5ème-6ème", "Niveau 3", "Catégorie A")
- Affichage: Majuscules
- Valeur par défaut: "5ème-6ème"

### Spécialité
- Format: Texte libre (ex: "Électricité Générale", "Plomberie")
- Affichage: Majuscules
- Valeur par défaut: Titre de la formation

---

## 🎨 Affichage Bilingue

Les champs s'affichent en français ET en anglais:

```
FRANÇAIS                          ANGLAIS
─────────────────────────────────────────────
Lieu de Naissance: YAOUNDÉ       Place of Birth: YAOUNDÉ
Spécialité: ÉLECTRICITÉ          Speciality: ELECTRICITY
Classification: 5ème-6ème        Occupation Category: 5th-6th
```

---

## 🔍 Vérification

### Avant la Mise à Jour
```
❌ Les champs n'étaient pas affichés
❌ Les données importées étaient perdues
```

### Après la Mise à Jour
```
✅ Les champs sont affichés
✅ Les données importées sont visibles
✅ Les données manuelles sont visibles
```

---

## 📞 Besoin d'Aide?

### Problème: Les champs ne s'affichent pas
**Solution**: Redémarrez le serveur Django
```bash
python manage.py runserver
```

### Problème: Les données importées ne s'affichent pas
**Solution**: Vérifiez que le fichier Excel a les bonnes colonnes
- Session
- Niveau
- Specialité

### Problème: Les valeurs par défaut ne s'affichent pas
**Solution**: Vérifiez que vous avez rempli au moins la formation

---

## 📚 Documentation Complète

Pour plus de détails, consultez:
- `MISE_A_JOUR_CHAMPS_ATTESTATION.md` - Détails techniques
- `VERIFICATION_MISE_A_JOUR.md` - Checklist complète
- `RESUME_MISE_A_JOUR_JANVIER_2025.md` - Vue d'ensemble

---

## ✨ Résumé

Les trois nouveaux champs (Session, Niveau, Spécialité) sont maintenant correctement affichés dans les attestations et certificats. Vous pouvez les remplir manuellement ou les importer depuis Excel.

**Statut**: ✅ **OPÉRATIONNEL**

---

**Date**: 2025-01-17
**Version**: 1.0

