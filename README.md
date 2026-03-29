# Application de Gestion d'Emploi du Temps

Une application web développée avec Flask permettant de gérer l'emploi du temps d'une formation.

## 🎯 Fonctionnalités

### A. Configuration de la Formation
- Paramétrage du nom de la formation
- Définition du nombre de groupes TD et TP
- Les CM sont considérés par défaut comme un groupe unique

### B. Gestion de la Maquette (Modules)
- Enregistrement des modules/unités d'enseignement
- Définition des volumes horaires (CM, TD, TP)

### C. Gestion des Intervenants
- Saisie et gestion des enseignants
- Affectation d'heures par module et type de séance
- Vérification de la cohérence des affectations

### D. Planification des Créneaux
- Ajout de séances avec date, heure et durée
- Calcul automatique de l'heure de fin
- Vérification des quotas d'heures
- Alerte en cas de dépassement
- Affichage du planning avec impression papier/PDF

## 💻 Prérequis

- Python 3.8+
- pip
- Un navigateur web moderne

## 🚀 Installation

### 1. Cloner le projet

```bash
cd ProjetWebLydia
```

### 2. Créer un environnement virtuel

```bash
python3 -m venv venv
source venv/bin/activate  # Sur macOS/Linux
# ou
venv\Scripts\activate  # Sur Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Initialiser la base de données

```bash
python init_db.py
```

Cela créera une base de données SQLite avec des données d'exemple.

### 5. Lancer l'application

```bash
python run.py
```

Accédez à l'application via: **http://localhost:5000**

## 📁 Structure du Projet

```
ProjetWebLydia/
├── app/
│   ├── __init__.py              # Initialisation Flask
│   ├── models.py                # Modèles SQLAlchemy
│   ├── forms.py                 # Formulaires WTF
│   ├── routes.py                # Routes et contrôleurs
│   ├── templates/               # Templates Jinja2
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── formation/
│   │   ├── module/
│   │   ├── enseignant/
│   │   ├── affectation/
│   │   └── seance/
│   └── static/                  # Fichiers statiques
│       ├── css/
│       └── js/
├── run.py                       # Lanceur principal
├── init_db.py                   # Script d'initialisation DB
├── requirements.txt             # Dépendances
└── README.md                    # Cette documentation
```

## 🗄️ Modèle de Données

### Formation
- `id` (PK)
- `nom` (unique)
- `nb_groupes_td`
- `nb_groupes_tp`
- `date_creation`

### Module
- `id` (PK)
- `formation_id` (FK)
- `code` (unique par formation)
- `libelle`
- `heures_cm`, `heures_td`, `heures_tp`

### Enseignant
- `id` (PK)
- `formation_id` (FK)
- `nom`
- `prenom`

### Affectation
- `id` (PK)
- `module_id` (FK)
- `enseignant_id` (FK)
- `heures_cm`, `heures_td`, `heures_tp`

### Seance
- `id` (PK)
- `formation_id` (FK)
- `module_id` (FK)
- `enseignant_id` (FK)
- `type_seance` (CM/TD/TP)
- `date`
- `heure_debut`
- `duree`
- `groupe_td`, `groupe_tp`
- `description`

## 🔧 Technologies Utilisées

### Backend
- **Python 3.x**
- **Flask** - Framework web
- **SQLAlchemy** - ORM pour la base de données
- **Flask-WTF** - Validation des formulaires
- **SQLite** - Base de données

### Frontend
- **Jinja2** - Moteur de templates
- **Bootstrap 5** - Framework CSS
- **JavaScript** - Interactivité

## 📝 Guide d'Utilisation

### 1. Créer une Formation
- Aller à "Nouvelle Formation"
- Remplir le nom, le nombre de groupes TD et TP

### 2. Ajouter des Modules
- Accéder à la formation créée
- Cliquer sur "Ajouter un Module"
- Définir le code, libellé et volumes horaires

### 3. Gérer les Enseignants
- Dans la formation, cliquer sur l'onglet "Enseignants"
- Ajouter les enseignants avec nom et prénom

### 4. Affecter les Heures
- Accéder au module
- Affecter les heures de chaque type (CM, TD, TP) à chaque enseignant
- L'application vérifie la cohérence

### 5. Planifier les Séances
- Aller dans l'onglet "Séances"
- Cliquer sur "Planifier une Séance"
- Remplir les informations: module, enseignant, date, heure, durée
- L'heure de fin est calculée automatiquement
- Une alerte apparaît si dépassement du quota

### 6. Consulter le Planning
- Cliquer sur le bouton "Planning"
- Afficher ou imprimer le planning complet

## ⚠️ Alertes et Vérifications

L'application affiche une alerte **⚠️ ATTENTION** lorsque:
- Une nouvelle séance dépasse le quota d'heures prévu pour ce type de séance et ce module
- Les heures affectées aux enseignants ne correspondent pas aux heures prévues

## 📊 Vue Résumé

Dans l'onglet "Résumé" de chaque formation, visualisez:
- Le taux de planification pour chaque module
- Les heures placées vs prévues
- Des barres de progression pour chaque type de séance

## 🖨️ Impression

- Version imprimable du planning optimisée pour l'impression papier
- Mise en page correcte avec bordures et formatage
- Support PDF via l'impression du navigateur

## 🐛 Dépannage

### La base de données ne se crée pas
```bash
# Supprimer l'ancienne BD (si elle existe)
rm emploi_temps_dev.db
# Réinitialiser
python init_db.py
```

### L'application ne démarre pas
- Vérifier que toutes les dépendances sont installées: `pip install -r requirements.txt`
- Vérifier le port 5000 n'est pas déjà utilisé

### Problèmes d'affichage
- Vider le cache du navigateur (Ctrl+Shift+Del)
- Actualiser la page (Ctrl+F5)

## 📄 Livrables

Le projet contient tous les éléments demandés:

1. ✅ **Modèle conceptuel de données** - Voir [Modèle de Données](#-modèle-de-données)
2. ✅ **Code Source** - Tous les fichiers `.py`, `.html`, CSS et JS
3. ✅ **Base de données pré-remplie** - Généré par `init_db.py`
4. ✅ **Fichier de dépendances** - `requirements.txt`

## 👥 Auteur

Projet créé selon l'énoncé de projet BUT Informatique.

## 📞 Support

Pour toute question ou problème, veuillez consulter le README ou les commentaires dans le code.

---

**Bonne utilisation!** 📅✨
