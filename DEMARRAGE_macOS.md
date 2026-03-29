# Guide Démarrage Rapide - macOS

## 🚀 Démarrage en 3 Commandes

```bash
# 1. Aller au dossier
cd /Users/eternel/Downloads/ProjetWebLydia

# 2. Exécuter le script automatique
chmod +x start.sh
./start.sh
```

**C'est tout!** L'application démarre automatiquement.

---

## 📱 Accéder à l'Application

Ouvrez votre navigateur Safari/Chrome et allez à:

```
http://localhost:5000
```

---

## 🎯 Premier Test

1. **Accueil** - Voir la formation d'exemple "BUT Informatique"
2. **Modules** - Voir les 4 modules avec leurs heures
3. **Enseignants** - Voir les 6 professeurs
4. **Séances** - Voir les 20 séances planifiées
5. **Planning** - Cliquer sur "Planning" pour voir le calendrier

---

## 🔧 Installation Manuelle (si start.sh ne fonctionne pas)

```bash
# Aller au dossier
cd /Users/eternel/Downloads/ProjetWebLydia

# Créer l'environnement
python3 -m venv venv

# Activer
source venv/bin/activate

# Installer
pip install -r requirements.txt

# Initialiser
python init_db.py

# Lancer
python run.py
```

---

## 🛑 Arrêter l'Application

Dans le Terminal où elle tourne, pressez: **Ctrl+C**

---

## 🌐 Accéder avec d'autres Appareils

Si vous voulez accéder depuis un autre Mac/iPhone/PC sur le réseau:

1. Ouvrir Terminal
2. Taper: `ifconfig | grep inet`
3. Chercher l'adresse commençant par 192.168 ou 10.
4. Utiliser: `http://VOTRE_IP:5000` (ex: http://192.168.1.42:5000)

---

## 📋 Points de Repère dans le Code

- **Modèles**: `app/models.py` (Formation, Module, Enseignant, etc.)
- **Routes**: `app/routes.py` (toutes les URLs)
- **Templates**: `app/templates/` (pages HTML)
- **Base de données**: `emploi_temps_dev.db` (créée après `init_db.py`)

---

## 💡 Astuces macOS

- **Ouvrir Terminal**: Cmd+Space, taper "Terminal"
- **Copier/Coller dans Terminal**: Cmd+C / Cmd+V
- **Aller au dossier rapidement**: 
  ```bash
  open /Users/eternel/Downloads/ProjetWebLydia
  ```
- **Vider cache navigateur**: Cmd+Shift+Delete

---

## 🆘 Problèmes Courants

### "Python3 not found"
```bash
# Installer Homebrew d'abord
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install python3
```

### "Port 5000 already in use"
```bash
# Utiliser un autre port
export FLASK_PORT=5001
flask run --port 5001
```

### "Database locked"
```bash
# Supprimer et réinitialiser
rm emploi_temps_dev.db
python init_db.py
```

---

## 📚 Documentation

- **Générale**: README.md
- **Installation détaillée**: INSTALLATION.md
- **Base de données**: MODELE_DONNEES.md
- **API/Routes**: API.md

---

## ✨ Bonne Utilisation!

L'application est maintenant opérationnelle. Testez les fonctionnalités:
- Créer une formation
- Ajouter des modules
- Affecter des enseignants
- Planifier des séances
- Imprimer le planning

---

*Guide macOS - Projet Gestion d'Emploi du Temps - 2025*
