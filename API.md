# Documentation API

## Routes Principales

### Accueil
- **GET** `/` - Page d'accueil avec liste des formations

---

## Routes Formation

### Lister/Afficher
- **GET** `/formation/<id>` - Voir les détails d'une formation

### Créer
- **GET** `/formation/new` - Formulaire de création
- **POST** `/formation/new` - Créer une nouvelle formation

### Modifier
- **GET** `/formation/<id>/edit` - Formulaire de modification
- **POST** `/formation/<id>/edit` - Mettre à jour une formation

### Supprimer
- **POST** `/formation/<id>/delete` - Supprimer une formation

### API
- **GET** `/formation/<id>/api/resume` - Récupérer le résumé en JSON

---

## Routes Module

### Créer
- **GET** `/module/<formation_id>/new` - Formulaire de création
- **POST** `/module/<formation_id>/new` - Créer un module

### Afficher
- **GET** `/module/<id>` - Voir les détails d'un module

### Modifier
- **GET** `/module/<id>/edit` - Formulaire de modification
- **POST** `/module/<id>/edit` - Mettre à jour un module

### Supprimer
- **POST** `/module/<id>/delete` - Supprimer un module

---

## Routes Enseignant

### Créer
- **GET** `/enseignant/<formation_id>/new` - Formulaire de création
- **POST** `/enseignant/<formation_id>/new` - Créer un enseignant

### Modifier
- **GET** `/enseignant/<id>/edit` - Formulaire de modification
- **POST** `/enseignant/<id>/edit` - Mettre à jour un enseignant

### Supprimer
- **POST** `/enseignant/<id>/delete` - Supprimer un enseignant

---

## Routes Affectation

### Créer
- **GET** `/affectation/<module_id>/new` - Formulaire d'affectation
- **POST** `/affectation/<module_id>/new` - Créer une affectation

### Supprimer
- **POST** `/affectation/<id>/delete` - Supprimer une affectation

---

## Routes Séance

### Créer
- **GET** `/seance/<formation_id>/new` - Formulaire de création
- **POST** `/seance/<formation_id>/new` - Planifier une séance

### Modifier
- **GET** `/seance/<id>/edit` - Formulaire de modification
- **POST** `/seance/<id>/edit` - Mettre à jour une séance

### Supprimer
- **POST** `/seance/<id>/delete` - Supprimer une séance

### Afficher
- **GET** `/seance/<formation_id>/planning` - Afficher le planning
- **GET** `/seance/<formation_id>/planning-print` - Version imprimable

---

## Format de Réponse API

### GET /formation/<id>/api/resume

**Réponse JSON:**
```json
{
  "id": 1,
  "nom": "BUT Informatique - 1ère Année",
  "nb_modules": 4,
  "nb_enseignants": 6,
  "nb_seances": 15,
  "modules": [
    {
      "id": 1,
      "code": "ALG101",
      "heures_prevues": {
        "CM": 20,
        "TD": 20,
        "TP": 30
      },
      "heures_placees": {
        "CM": 8,
        "TD": 10,
        "TP": 15
      },
      "pourcentage_cm": 40,
      "pourcentage_td": 50,
      "pourcentage_tp": 50
    }
  ]
}
```

---

## Codes de Statut HTTP

| Code | Signification |
|------|---------------|
| 200 | OK - Requête réussie |
| 201 | Created - Ressource créée |
| 302 | Found - Redirection |
| 400 | Bad Request - Mauvaise requête |
| 404 | Not Found - Ressource non trouvée |
| 405 | Method Not Allowed - Méthode non autorisée |
| 500 | Internal Server Error - Erreur serveur |

---

## Règles de Validation

### Formation
- `nom` : Requis, unique, 3-200 caractères
- `nb_groupes_td` : Requis, ≥ 1
- `nb_groupes_tp` : Requis, ≥ 1

### Module
- `code` : Requis, 1-50 caractères, unique par formation
- `libelle` : Requis, 3-200 caractères
- `heures_cm` : Requis, ≥ 0
- `heures_td` : Requis, ≥ 0
- `heures_tp` : Requis, ≥ 0

### Enseignant
- `nom` : Requis, 1-100 caractères
- `prenom` : Requis, 1-100 caractères

### Affectation
- `enseignant_id` : Requis
- `heures_cm` : Requis, ≥ 0
- `heures_td` : Requis, ≥ 0
- `heures_tp` : Requis, ≥ 0
- Un enseignant ne peut être affecté qu'une fois par module

### Seance
- `module_id` : Requis
- `enseignant_id` : Requis
- `type_seance` : Requis (CM, TD, TP)
- `date` : Requis, format DATE
- `heure_debut` : Requis, format HH:MM
- `duree` : Requis, 0.5-8 heures
- `groupe_td` : Optionnel, 1 à nb_groupes_td
- `groupe_tp` : Optionnel, 1 à nb_groupes_tp
- `description` : Optionnel, max 500 caractères

---

## Exemples de Requête

### Créer une formation
```html
POST /formation/new
Content-Type: application/x-www-form-urlencoded

nom=BUT+Informatique&nb_groupes_td=2&nb_groupes_tp=4
```

### Planifier une séance
```html
POST /seance/1/new
Content-Type: application/x-www-form-urlencoded

module_id=1&enseignant_id=1&type_seance=CM&date=2025-04-01&heure_debut=08:00&duree=2
```

---

## Authentification

Actuellement, l'application n'a **pas de système d'authentification**.
Pour une utilisation en production, ajouter:
- Flask-Login
- Hachage des mots de passe
- Gestion des sessions

---

## Limites et Contraintes

1. **Pas d'authentification** - Accès libre
2. **Pas de pagination** - Toutes les données chargées
3. **Pas de validation côté client avancée** - Validation de base Bootstrap
4. **Pas de recherche/filtrage** - Navigation complète requise
5. **Pas de gestion des conflits** - Chevauchement possible des créneaux

---

## Améliorations Futures

- [ ] Système d'authentification multi-utilisateur
- [ ] Détection des conflits de planification
- [ ] Export en Excel/iCal
- [ ] Gestion des absences
- [ ] Statistiques détaillées
- [ ] Dashboard avec graphiques
- [ ] API REST complète
- [ ] Application mobile
- [ ] Notifications automatiques

---

*Documentation API - Version 1.0*
