# Format du Fichier Excel pour l'Importation de Certificats

## 📋 Vue d'ensemble

Le système accepte les fichiers Excel (.xlsx) pour importer en masse des certificats et générer automatiquement les attestations et certificats PDF.

## 📊 Structure du Fichier Excel

Le fichier Excel doit contenir une feuille de calcul avec les colonnes suivantes:

### Colonnes Obligatoires

| Colonne | Type | Description | Exemple |
|---------|------|-------------|---------|
| **Nom** | Texte | Nom de famille du citoyen | BIDONG |
| **Prenom** | Texte | Prénom du citoyen | KIAN LAURENT |
| **Decision** | Texte | Résultat de l'examen (doit être "Admis") | Admis |
| **Formation** | Texte | Titre exact de la formation | CONSTRUCTION EN OUVRAGE METALLIQUE |
| **Date_Debut** | Date | Date de début de la formation (YYYY-MM-DD) | 2025-01-15 |
| **Date_Fin** | Date | Date de fin de la formation (YYYY-MM-DD) | 2025-09-15 |
| **Date_Obtention** | Date | Date d'obtention du certificat (YYYY-MM-DD) | 2025-09-20 |
| **Mention** | Texte | Mention obtenue (Satisfaisant, Bien, Très Bien) | Bien |

### Colonnes Optionnelles (Nouveaux Champs)

| Colonne | Type | Description | Exemple |
|---------|------|-------------|---------|
| **Session** | Texte | Session de formation | Septembre 2025 |
| **Lieu_Naissance** | Texte | Lieu de naissance du citoyen | BAFIA |
| **Niveau** | Texte | Niveau de classification professionnelle | 5ème-6ème |
| **Specialité** | Texte | Spécialité ou domaine de formation | CONSTRUCTION EN OUVRAGE METALLIQUE |

## 📝 Règles d'Importation

### 1. Format des Dates
- Format requis: **YYYY-MM-DD** (ISO 8601)
- Exemples valides:
  - `2025-01-15` ✅
  - `2025-09-20` ✅
- Exemples invalides:
  - `15/01/2025` ❌
  - `01-15-2025` ❌
  - `15 janvier 2025` ❌

### 2. Décision
- Seules les lignes avec **"Admis"** seront traitées
- Les autres décisions (Échec, Ajourné, etc.) seront ignorées
- La valeur est insensible à la casse (admis, ADMIS, Admis = accepté)

### 3. Formation
- Le titre de la formation doit correspondre exactement à une formation existante dans le système
- La recherche est insensible à la casse
- Si la formation n'existe pas, la ligne sera ignorée avec une erreur

### 4. Noms et Prénoms
- Les espaces inutiles seront supprimés automatiquement
- Les caractères spéciaux sont acceptés (accents, tirets, etc.)

### 5. Champs Optionnels
- Si un champ optionnel est vide, une valeur par défaut sera utilisée:
  - **Session**: Dérivée de la date d'obtention
  - **Lieu_Naissance**: "Non spécifié"
  - **Niveau**: "5ème-6ème"
  - **Specialité**: Titre de la formation

## 📥 Exemple de Fichier Excel

Voici un exemple complet avec tous les champs:

```
Nom              | Prenom           | Decision | Formation                          | Date_Debut | Date_Fin   | Date_Obtention | Mention      | Session        | Lieu_Naissance | Niveau      | Specialité
BIDONG           | KIAN LAURENT     | Admis    | CONSTRUCTION EN OUVRAGE METALLIQUE | 2025-01-15 | 2025-09-15 | 2025-09-20     | Bien         | Septembre 2025 | BAFIA          | 5ème-6ème   | CONSTRUCTION EN OUVRAGE METALLIQUE
NKOMO            | JEAN PAUL        | Admis    | ELECTRICITE BATIMENT              | 2025-02-01 | 2025-10-01 | 2025-10-05     | Satisfaisant | Octobre 2025   | DOUALA         | 5ème-6ème   | ELECTRICITE BATIMENT
TALLA            | MARIE            | Admis    | PLOMBERIE SANITAIRE               | 2025-01-20 | 2025-08-20 | 2025-08-25     | Très Bien    | Août 2025      | YAOUNDÉ        | 5ème-6ème   | PLOMBERIE SANITAIRE
```

## 🔄 Processus d'Importation

1. **Préparation du fichier**
   - Créez un fichier Excel avec les colonnes requises
   - Remplissez les données selon les règles ci-dessus
   - Enregistrez en format `.xlsx`

2. **Accès à l'importation**
   - Connectez-vous en tant que Gestionnaire ou Administrateur
   - Allez à **Importer Certificats**
   - Sélectionnez votre fichier Excel

3. **Validation**
   - Le système vérifie les colonnes obligatoires
   - Le système valide les formats de date
   - Le système vérifie l'existence des formations

4. **Génération**
   - Les certificats sont créés dans la base de données
   - Les attestations HTML sont générées
   - Les certificats PDF sont générés (pour les "Admis" uniquement)

5. **Rapport**
   - Un rapport détaillé est affiché avec:
     - Nombre de certificats créés
     - Nombre d'attestations générées
     - Nombre de certificats PDF générés
     - Liste des erreurs (le cas échéant)

## ⚠️ Messages d'Erreur Courants

| Erreur | Cause | Solution |
|--------|-------|----------|
| "Colonnes manquantes: nom, prenom..." | Des colonnes obligatoires manquent | Vérifiez que toutes les colonnes obligatoires sont présentes |
| "Formation 'XXX' non trouvée" | La formation n'existe pas dans le système | Créez la formation ou vérifiez l'orthographe |
| "Format de date invalide" | Les dates ne sont pas au format YYYY-MM-DD | Convertissez les dates au format ISO 8601 |
| "Données incomplètes" | Des champs obligatoires sont vides | Remplissez tous les champs obligatoires |

## 💡 Conseils Pratiques

### Préparation dans Excel
1. Utilisez les en-têtes exacts (respectez la casse)
2. Formatez les colonnes de date en texte avant d'exporter
3. Vérifiez qu'il n'y a pas de lignes vides au début
4. Supprimez les lignes vides à la fin du fichier

### Validation avant Importation
1. Vérifiez que toutes les formations existent dans le système
2. Vérifiez que les dates sont au bon format
3. Vérifiez que la colonne "Decision" contient "Admis"
4. Testez avec quelques lignes avant d'importer en masse

### Après Importation
1. Vérifiez le rapport d'importation
2. Consultez la liste des certificats créés
3. Vérifiez les attestations générées
4. Téléchargez les certificats PDF

## 📱 Téléchargement d'un Modèle

Un fichier modèle `exemple_import_certificats.xlsx` est disponible dans le dossier du projet. Vous pouvez l'utiliser comme base pour vos importations.

## 🔗 Liens Utiles

- [Importer des Certificats](http://127.0.0.1:8000/importer-certificats/)
- [Liste des Certificats](http://127.0.0.1:8000/liste-certificats/)
- [Gestion des Formations](http://127.0.0.1:8000/liste-formations/)

