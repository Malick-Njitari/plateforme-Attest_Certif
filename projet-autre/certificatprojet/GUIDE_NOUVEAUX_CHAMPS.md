# Guide des Nouveaux Champs d'Importation Excel

## 🆕 Nouveaux Champs Ajoutés

Le système a été mis à jour pour supporter 4 nouveaux champs optionnels lors de l'importation de certificats via Excel:

### 1. **Session**
- **Type**: Texte
- **Description**: Session de formation (ex: "Septembre 2025", "Octobre 2025")
- **Utilité**: Identifie la période de formation
- **Exemple**: `Septembre 2025`
- **Valeur par défaut**: Dérivée automatiquement de la date d'obtention

### 2. **Lieu_Naissance**
- **Type**: Texte
- **Description**: Lieu de naissance du citoyen
- **Utilité**: Complète les informations personnelles du citoyen
- **Exemple**: `BAFIA`, `DOUALA`, `YAOUNDÉ`
- **Valeur par défaut**: "Non spécifié"

### 3. **Niveau**
- **Type**: Texte
- **Description**: Niveau de classification professionnelle selon le code du travail camerounais
- **Utilité**: Indique la catégorie professionnelle
- **Exemple**: `5ème-6ème`, `3ème-4ème`, `1ère-2ème`
- **Valeur par défaut**: "5ème-6ème"

### 4. **Specialité**
- **Type**: Texte
- **Description**: Spécialité ou domaine de formation
- **Utilité**: Précise le domaine d'expertise
- **Exemple**: `CONSTRUCTION EN OUVRAGE METALLIQUE`, `ELECTRICITE BATIMENT`
- **Valeur par défaut**: Titre de la formation

## 📊 Exemple Complet avec Nouveaux Champs

```
Nom      | Prenom        | Decision | Formation                          | Date_Debut | Date_Fin   | Date_Obtention | Mention      | Session        | Lieu_Naissance | Niveau      | Specialité
---------|---------------|----------|------------------------------------|-----------|-----------|--------------|-----------|-----------|-----------|-----------
BIDONG   | KIAN LAURENT  | Admis    | CONSTRUCTION EN OUVRAGE METALLIQUE | 2025-01-15| 2025-09-15| 2025-09-20    | Bien         | Septembre 2025 | BAFIA          | 5ème-6ème   | CONSTRUCTION EN OUVRAGE METALLIQUE
NKOMO    | JEAN PAUL     | Admis    | ELECTRICITE BATIMENT              | 2025-02-01| 2025-10-01| 2025-10-05    | Satisfaisant | Octobre 2025   | DOUALA         | 5ème-6ème   | ELECTRICITE BATIMENT
TALLA    | MARIE         | Admis    | PLOMBERIE SANITAIRE               | 2025-01-20| 2025-08-20| 2025-08-25    | Très Bien    | Août 2025      | YAOUNDÉ        | 5ème-6ème   | PLOMBERIE SANITAIRE
```

## 🔄 Mise à Jour des Fichiers Excel

Les fichiers d'exemple ont été automatiquement mis à jour:

- ✅ `exemple_import_certificats.xlsx` - Fichier modèle avec tous les champs
- ✅ `test_import.xlsx` - Fichier de test avec données d'exemple

### Exécuter la Mise à Jour Manuellement

Si vous avez des fichiers Excel personnalisés, vous pouvez les mettre à jour en exécutant:

```bash
python certifprojet/update_excel_templates.py
```

Ce script:
1. Ajoute les colonnes manquantes
2. Remplit les données d'exemple
3. Formate les en-têtes
4. Ajuste la largeur des colonnes

## 📝 Remplissage des Champs

### Session
- Format libre, mais recommandé: `Mois Année` (ex: `Septembre 2025`)
- Peut aussi être: `Session 1 2025`, `Trimestre 3 2025`, etc.
- Si vide, sera automatiquement rempli avec le mois/année de la date d'obtention

### Lieu_Naissance
- Nom de la ville ou région
- Respectez la casse pour la cohérence (ex: `YAOUNDÉ`, `DOUALA`, `BAFIA`)
- Si vide, sera remplacé par "Non spécifié"

### Niveau
- Utilisez les catégories du code du travail camerounais:
  - `5ème-6ème` - Ouvriers qualifiés
  - `3ème-4ème` - Techniciens
  - `1ère-2ème` - Cadres
- Si vide, sera défini à `5ème-6ème`

### Specialité
- Doit correspondre au domaine de la formation
- Peut être identique au titre de la formation
- Si vide, sera copié du titre de la formation

## 🎯 Cas d'Usage

### Cas 1: Importation Minimale (Champs Optionnels Vides)
```
Nom    | Prenom | Decision | Formation | Date_Debut | Date_Fin   | Date_Obtention | Mention | Session | Lieu_Naissance | Niveau | Specialité
DUPONT | JEAN   | Admis    | PLOMBERIE | 2025-01-01 | 2025-06-01 | 2025-06-05     | Bien    |         |                |        |
```
**Résultat**: Les champs optionnels seront remplis avec les valeurs par défaut

### Cas 2: Importation Complète (Tous les Champs)
```
Nom    | Prenom | Decision | Formation | Date_Debut | Date_Fin   | Date_Obtention | Mention | Session        | Lieu_Naissance | Niveau      | Specialité
DUPONT | JEAN   | Admis    | PLOMBERIE | 2025-01-01 | 2025-06-01 | 2025-06-05     | Bien    | Juin 2025      | YAOUNDÉ        | 5ème-6ème   | PLOMBERIE SANITAIRE
```
**Résultat**: Tous les champs seront utilisés tels que fournis

## 📋 Affichage dans les Attestations et Certificats

Les nouveaux champs s'affichent automatiquement dans:

### Attestation de Réussite
- **Session**: "Vu le procès-verbal de délibération des examens nationaux de fin de cycle de formation professionnelle, session de **[Session]**"
- **Lieu_Naissance**: "Né(e) le [Date] À **[Lieu_Naissance]**"
- **Niveau**: "Classification Professionnelle : **[Niveau]** Catégorie"
- **Specialité**: "Spécialité : **[Specialité]**"

### Certificat de Réussite
- Affichage identique à l'attestation
- Tous les champs sont intégrés dans le document

## ✅ Checklist d'Importation

Avant d'importer votre fichier Excel:

- [ ] Tous les en-têtes sont présents (colonnes obligatoires)
- [ ] Les dates sont au format YYYY-MM-DD
- [ ] La colonne "Decision" contient "Admis"
- [ ] Les formations existent dans le système
- [ ] Les nouveaux champs optionnels sont remplis (ou laissés vides)
- [ ] Pas de lignes vides au début du fichier
- [ ] Pas de lignes vides à la fin du fichier

## 🚀 Processus d'Importation

1. **Préparez votre fichier Excel**
   - Utilisez le modèle `exemple_import_certificats.xlsx`
   - Remplissez les données
   - Enregistrez en format `.xlsx`

2. **Connectez-vous au système**
   - Allez à `http://127.0.0.1:8000/`
   - Connectez-vous en tant que Gestionnaire ou Administrateur

3. **Accédez à l'importation**
   - Cliquez sur **Importer Certificats**
   - Sélectionnez votre fichier Excel

4. **Vérifiez le rapport**
   - Consultez le nombre de certificats créés
   - Vérifiez les erreurs (le cas échéant)
   - Téléchargez les certificats PDF

## 📞 Support

Pour toute question sur les nouveaux champs:
- Consultez le fichier `FORMAT_EXCEL_IMPORT.md`
- Vérifiez les fichiers d'exemple
- Contactez l'administrateur système

