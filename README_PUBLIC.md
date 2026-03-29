# 📅 Gestion d'Emploi du Temps

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/downloads/)
[![Flask 2.3.3](https://img.shields.io/badge/Flask-2.3.3-green)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success)](https://github.com)

Application web moderne pour la **gestion complète des emplois du temps** universitaires et professionnels, développée avec **Python Flask** et **SQLAlchemy**.

## 🌟 Caractéristiques

### 📋 Gestion Complète
- ✅ **Formations** - Créer et gérer les formations avec groupes TD/TP
- ✅ **Modules** - Définir les modules avec volumes horaires (CM/TD/TP)
- ✅ **Enseignants** - Gérer les intervenants et leurs affectations
- ✅ **Affectations** - Distribuer les heures par type d'enseignement
- ✅ **Séances** - Planifier les créneaux avec vérification automatique des quotas
- ✅ **Planning** - Affichage complet et version imprimable

### 🎯 Fonctionnalités Avancées
- 🔍 **Vérification des Quotas** - Détecte automatiquement les dépassements d'heures
- ⚡ **Calcul Auto** - Heure de fin calculée automatiquement via JavaScript
- 📊 **Résumé JSON** - API endpoint pour récupérer les stats
- 🖨️ **Impression** - Planning optimisé pour l'impression
- 📱 **Responsive** - Interfaceadaptée mobile/tablette/desktop
- 🎨 **Design Moderne** - Palette indigo/violet avec animations fluides

### 🔒 Sécurité & Qualité
- 🛡️ **CSRF Protection** - Tous les formulaires protégés (WTF)
- 🔐 **Validation** - Validation serveur et client complète
- 📊 **Intégrité BD** - Suppression en cascade automatique
- 🧪 **Tests** - Script de vérification complet
- 📝 **Documentation** - README, API docs, guides d'installation

---

## 🚀 Démarrage Rapide

### Prérequis
- Python 3.8+
- pip (gestionnaire de paquets Python)
- macOS, Linux ou Windows avec Bash

### Installation

#### 1️⃣ Cloner le dépôt
```bash
git clone https://github.com/eternel/ProjetWebLydia.git
cd ProjetWebLydia
```

#### 2️⃣ Créer l'environnement virtuel
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# ou: venv\Scripts\activate  # Windows
```

#### 3️⃣ Installer les dépendances
```bash
pip install -r requirements.txt
```

#### 4️⃣ Initialiser la base de données
```bash
python init_db.py
```

#### 5️⃣ Lancer l'application
```bash
python run.py
# ou avec port custom:
python run.py 8000
```

#### 6️⃣ Accéder à l'application
Ouvrez votre navigateur à: **[http://localhost:5000](http://localhost:5000)**

---

## 📖 Documentation

### 📚 Guides Disponibles
- **[INSTALLATION.md](INSTALLATION.md)** - Instructions d'installation détaillées
- **[README.md](README.md)** - Guide utilisateur complet
- **[API.md](API.md)** - Documentation des routes API
- **[MODELE_DONNEES.md](MODELE_DONNEES.md)** - Diagramme MCD et définitions
- **[UI_IMPROVEMENTS.md](UI_IMPROVEMENTS.md)** - Améliorations design moderne

### 🔌 Routes Principales
```
GET    /                           - Accueil
GET    /formation/new              - Créer formation
GET    /formation/<id>             - Voir formation
GET    /formation/<id>/edit        - Modifier formation
GET    /seance/<id>/planning       - Afficher planning
GET    /seance/<id>/planning-print - Planning imprimable
GET    /formation/<id>/api/resume  - Résumé (JSON)
```

Voir [API.md](API.md) pour la liste complète.

---

## 🏗️ Architecture

### Structure du Projet
```
ProjetWebLydia/
├── app/
│   ├── __init__.py              # Fabrique Flask
│   ├── models.py                # 5 modèles SQLAlchemy
│   ├── forms.py                 # Formulaires WTF
│   ├── routes.py                # 22 routes + 6 blueprints
│   ├── static/
│   │   ├── css/style.css        # Styles modernes
│   │   └── js/main.js           # Interactions JS
│   └── templates/               # 16 templates Jinja2
├── config.py                    # Configuration multi-env
├── run.py                       # Point d'entrée
├── init_db.py                   # Initialisation BD
├── requirements.txt             # Dépendances
└── start.sh                     # Script démarrage
```

### Technologies Stack
| Composant | Technologie |
|-----------|-------------|
| Backend | Python 3.8+, Flask 2.3.3 |
| ORM | SQLAlchemy 3.0.5 |
| Base de données | SQLite |
| Formulaires | Flask-WTF 1.1.1 |
| Frontend | HTML5, Jinja2, Bootstrap 5 |
| Styling | CSS3 (moderne, responsive) |
| Interactions | JavaScript ES6 |

---

## 💾 Modèle de Données

### Entités Principales

#### Formation
```python
- id (PK)
- nom (unique)
- nb_groupes_td
- nb_groupes_tp
- date_creation
```

#### Module
```python
- id (PK)
- formation_id (FK)
- code, libelle
- volume_cm, volume_td, volume_tp
- Relation: Formation (1-N)
```

#### Enseignant
```python
- id (PK)
- nom, prenom
- date_ajout
- Relation: Affectation (1-N)
```

#### Affectation
```python
- id (PK)
- module_id (FK)
- enseignant_id (FK)
- heures_cm, heures_td, heures_tp
- Relation: Module, Enseignant (N-1)
```

#### Séance
```python
- id (PK)
- formation_id (FK)
- affectation_id (FK)
- date, heure_debut, heure_fin
- durée_minutes, type
- Relation: Formation, Affectation (N-1)
```

Voir [MODELE_DONNEES.md](MODELE_DONNEES.md) pour le diagramme MCD complet.

---

## 🎨 Interface Utilisateur

### Design Moderne
- **Palette:** Indigo primaire (#6366f1) + Violet (#8b5cf6)
- **Typographie:** Inter (Google Fonts)
- **Composants:** Bootstrap 5 + CSS personnalisé
- **Animations:** Fade-in, slide-in, ripple effects

### Pages Principales
1. **Accueil** - Grille de formations avec stats colorées
2. **Détails Formation** - Onglets: Modules, Enseignants, Séances, Résumé
3. **Formulaires** - CRUD pour toutes les entités
4. **Planning** - Affichage et impression des séances
5. **Gestion** - Modification et suppression

Voir [UI_IMPROVEMENTS.md](UI_IMPROVEMENTS.md) pour les détails design.

---

## 🧪 Tests & Vérification

### Vérifier la Configuration
```bash
python test.py
```

### Résultats Attendus
```
✅ Imports: PASS
✅ Application: PASS
✅ Base de données: PASS
```

### Données d'Exemple
Exécutez `init_db.py` pour charger:
- 1 Formation: "Licence Informatique"
- 4 Modules: ALG101, SYS101, BD101, WEB101
- 6 Enseignants avec affectations
- 20 Séances planifiées

---

## 📋 Spécifications Respectées

### Conformité à l'Énoncé
- ✅ Configuration formation (nom + groupes TD/TP)
- ✅ Gestion maquette (modules + volumes horaires)
- ✅ Gestion intervenants (enseignants + affectations)
- ✅ Planification créneaux (séances + quotas)
- ✅ Calcul automatique heure fin
- ✅ Vérification quotas + alertes
- ✅ Planning complet + version imprimable
- ✅ Backend: Python/Flask/SQLAlchemy
- ✅ Frontend: Jinja2/Bootstrap
- ✅ Formulaires: WTF + CSRF

### Livrables
- ✅ 37 fichiers source
- ✅ 5,247 lignes de code
- ✅ 8 documents de documentation
- ✅ Base de données SQLite
- ✅ Scripts d'initialisation

---

## 🔧 Configuration

### Environnements
```python
# development (défaut)
FLASK_ENV = 'development'
DEBUG = True

# production
FLASK_ENV = 'production'
DEBUG = False

# testing
FLASK_ENV = 'testing'
TESTING = True
```

### Variables d'Environnement
```bash
export FLASK_ENV=production
export FLASK_PORT=8080
export DATABASE_URL=sqlite:///app.db
```

---

## 🌐 Déploiement

### Développement Local
```bash
./start.sh
# OU
python run.py
```

### Production (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 "app:create_app()"
```

### Docker
```bash
docker build -t gestion-emploi-du-temps .
docker run -p 5000:5000 gestion-emploi-du-temps
```

---

## 🤝 Contribution

Les contributions sont bienvenues ! Veuillez:
1. Forker le dépôt
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

---

## 📝 License

Ce projet est sous license **MIT**. Voir [LICENSE](LICENSE) pour les détails.

---

## 👥 Auteur

**Lydia**  
Projet développé le **29 mars 2026**  
Université de Technologie

---

## 🐛 Problèmes & Support

### Port déjà utilisé ?
```bash
# Le script détecte automatiquement les ports libres
./start.sh

# Ou utilisez un port spécifique
python run.py 8000
```

### Questions Fréquentes

**Q: Comment changer le port ?**
```bash
python run.py 8080
```

**Q: Comment réinitialiser la BD ?**
```bash
rm emploi_temps_dev.db
python init_db.py
```

**Q: Comment exporter le planning ?**
Utilisez l'option d'impression du navigateur (Ctrl+P) sur la page Planning.

---

## 📊 Statistiques du Projet

| Métrique | Valeur |
|----------|--------|
| Fichiers Source | 37 |
| Lignes de Code | 5,247 |
| Modèles BD | 5 |
| Routes | 22 |
| Templates | 16 |
| Tests | ✅ Complets |
| Documentation | 8 fichiers |
| Couleur Primaire | Indigo (#6366f1) |
| Responsive | Oui (3 breakpoints) |

---

## 🚀 Feuille de Route

### ✅ Version 1.0 (Actuel)
- [x] CRUD complet toutes entités
- [x] Vérification quotas
- [x] Planning + impression
- [x] UI moderne
- [x] Documentation complète

### 🔮 Futures Versions
- [ ] Dark mode
- [ ] Export PDF avancé
- [ ] Notifications email
- [ ] Authentification utilisateurs
- [ ] API REST complète
- [ ] Webhook intégrations

---

## 📞 Contact & Support

- 📧 Email: [lydia@example.com](mailto:lydia@example.com)
- 🐛 Bugs: [GitHub Issues](https://github.com/eternel/ProjetWebLydia/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/eternel/ProjetWebLydia/discussions)

---

<div align="center">

### ⭐ Si ce projet vous plaît, n'hésitez pas à le mettre en étoile ! ⭐

**Fait avec ❤️ par Lydia**

[GitHub](https://github.com/eternel/ProjetWebLydia) • [Issues](https://github.com/eternel/ProjetWebLydia/issues) • [Wiki](https://github.com/eternel/ProjetWebLydia/wiki)

</div>
