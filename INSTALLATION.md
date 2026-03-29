# Guide d'Installation

## 📋 Prérequis

- **macOS/Linux/Windows**
- **Python 3.8+** (vérifier avec `python3 --version`)
- **pip** (habituellement inclus avec Python)
- **Terminal/Invite de commande**

## 🚀 Installation Rapide (Recommandée)

### Sur macOS/Linux:

```bash
cd ProjetWebLydia
chmod +x start.sh
./start.sh
```

Le script automatisera:
1. Création de l'environnement virtuel
2. Installation des dépendances
3. Test de configuration
4. Initialisation de la BD
5. Démarrage de l'application

### Sur Windows:

```bash
cd ProjetWebLydia
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python test.py
python init_db.py
python run.py
```

## 🔧 Installation Manuelle Étape par Étape

### Étape 1: Créer un environnement virtuel

**macOS/Linux:**
```bash
cd ProjetWebLydia
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
cd ProjetWebLydia
python -m venv venv
venv\Scripts\activate
```

### Étape 2: Installer les dépendances

```bash
pip install -r requirements.txt
```

*Cela installera:*
- Flask 2.3.3
- Flask-SQLAlchemy 3.0.5
- Flask-WTF 1.1.1
- WTForms 3.0.1
- Et autres dépendances

### Étape 3: Tester la configuration

```bash
python test.py
```

Vous devriez voir:
```
✅ Tous les tests sont passés!
```

### Étape 4: Initialiser la base de données

```bash
python init_db.py
```

Cela crée:
- `emploi_temps_dev.db` avec des données d'exemple
- 1 formation (BUT Informatique)
- 4 modules
- 6 enseignants
- Des affectations et séances d'exemple

### Étape 5: Démarrer l'application

```bash
python run.py
```

Vous verrez:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

## 🌐 Accéder à l'Application

Ouvrez votre navigateur et allez à: **http://localhost:5000**

## 📁 Structure des Fichiers Créés

Après l'initialisation, votre répertoire contiendra:

```
ProjetWebLydia/
├── venv/                           # Environnement virtuel
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── routes.py
│   ├── templates/                  # Templates HTML
│   └── static/                     # CSS et JS
├── emploi_temps_dev.db             # Base de données SQLite
├── run.py                          # Lanceur principal
├── init_db.py                      # Script d'initialisation
├── config.py                       # Configuration
├── test.py                         # Tests
├── requirements.txt                # Dépendances
├── README.md                       # Documentation
├── MODELE_DONNEES.md              # Diagramme MCD
└── .gitignore
```

## 🐛 Dépannage

### Erreur: "Module not found"

**Solution:** Assurez-vous que l'environnement virtuel est activé
```bash
source venv/bin/activate          # macOS/Linux
# ou
venv\Scripts\activate             # Windows
```

### Erreur: "Port 5000 already in use"

**Solution:** Utiliser un autre port
```bash
export FLASK_PORT=5001            # macOS/Linux
flask run --port 5001
```

### La base de données ne s'initialise pas

**Solution:** Supprimer l'ancienne et réinitialiser
```bash
rm emploi_temps_dev.db
python init_db.py
```

### Problèmes d'affichage CSS/JS

**Solution:** Vider le cache du navigateur
- Ctrl+Shift+Del (ou Cmd+Shift+Del sur Mac)
- Supprimer les cookies et cache
- Rafraîchir la page (Ctrl+F5 ou Cmd+Shift+R)

## 🔄 Réinitialiser Complètement

Si vous avez des problèmes, vous pouvez tout réinitialiser:

```bash
# Désactiver l'environnement virtuel
deactivate

# Supprimer l'environnement
rm -rf venv

# Supprimer la base de données
rm -f emploi_temps_dev.db

# Recommencer depuis le début
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python init_db.py
python run.py
```

## 📝 Variables d'Environnement (Optionnel)

Pour la production, vous pouvez définir:

```bash
export FLASK_ENV=production
export FLASK_DEBUG=0
export SECRET_KEY=votre-clé-secrète
export DATABASE_URL=postgresql://user:pass@localhost/emploi_temps
```

## ✅ Vérification du Bon Fonctionnement

Une fois démarrée, l'application doit:

1. ✅ Charger la page d'accueil sans erreur
2. ✅ Afficher la formation d'exemple
3. ✅ Permettre de créer une nouvelle formation
4. ✅ Permettre de naviguer dans les onglets
5. ✅ Afficher le planning
6. ✅ Permettre l'impression

## 🎓 Premiers Pas

1. Allez à http://localhost:5000
2. Cliquez sur "Nouvelle Formation"
3. Créez une formation (ex: "Mon Premier Cours")
4. Ajoutez des modules
5. Ajoutez des enseignants
6. Affectez les heures
7. Planifiez les séances

## 📞 Support

Si vous rencontrez des problèmes:

1. Vérifiez que Python 3.8+ est installé
2. Vérifiez que les dépendances sont bien installées
3. Consultez le README.md pour plus d'informations
4. Regardez les fichiers de code commentés pour des explications

---

**Vous êtes maintenant prêt à utiliser l'application!** 🎉
