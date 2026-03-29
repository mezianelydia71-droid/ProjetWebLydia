#!/bin/bash

# Script de démarrage rapide pour l'application

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║   Application de Gestion d'Emploi du Temps - Démarrage Rapide  ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Vérifier Python
echo "📌 Vérification de Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    exit 1
fi
echo "✅ Python 3 trouvé: $(python3 --version)"
echo ""

# Créer l'environnement virtuel
if [ ! -d "venv" ]; then
    echo "📌 Création de l'environnement virtuel..."
    python3 -m venv venv
    echo "✅ Environnement virtuel créé"
fi
echo ""

# Activer l'environnement
echo "📌 Activation de l'environnement virtuel..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null
echo "✅ Environnement activé"
echo ""

# Installer les dépendances
echo "📌 Installation des dépendances..."
pip install -q -r requirements.txt
echo "✅ Dépendances installées"
echo ""

# Vérifier la configuration
echo "📌 Vérification de la configuration..."
python3 test.py
echo ""

# Initialiser la BD si elle n'existe pas
if [ ! -f "emploi_temps_dev.db" ]; then
    echo "📌 Initialisation de la base de données..."
    python3 init_db.py
    echo ""
fi

# Libérer le port 5000 si occupé (AirPlay Receiver sur macOS)
echo "📌 Détection du port disponible..."
PORT=5000

# Vérifier si le port 5000 est libre
if lsof -i :5000 >/dev/null 2>&1; then
    echo "⚠️  Port 5000 occupé (AirPlay Receiver sur macOS)"
    # Essayer des ports alternatifs
    for P in 5001 5002 5003 8000 8001 8080; do
        if ! lsof -i :$P >/dev/null 2>&1; then
            PORT=$P
            echo "✅ Port $PORT disponible - utilisation de ce port"
            break
        fi
    done
fi
echo ""

# Démarrer l'application
echo "🚀 Démarrage de l'application..."
echo "📍 Accédez à l'application via: http://localhost:$PORT"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter l'application"
echo ""

python3 run.py $PORT
