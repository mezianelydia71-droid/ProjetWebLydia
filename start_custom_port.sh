#!/bin/bash

# Script pour lancer l'application sur un port différent
# Utilisation: ./start_custom_port.sh [PORT]
# Exemple: ./start_custom_port.sh 5001

PORT=${1:-5000}

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║   Gestion d'Emploi du Temps - Démarrage sur Port $PORT           ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Vérifier si le port est déjà utilisé
if lsof -i :$PORT >/dev/null 2>&1; then
    echo "⚠️  Le port $PORT est occupé!"
    echo ""
    echo "Processus utilisant le port $PORT:"
    lsof -i :$PORT
    echo ""
    read -p "Voulez-vous tuer ce processus et continuer? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        PID=$(lsof -t -i :$PORT | head -1)
        if [ ! -z "$PID" ]; then
            kill -9 $PID 2>/dev/null
            sleep 2
            echo "✅ Processus arrêté"
        fi
    else
        echo "Annulation."
        exit 1
    fi
fi

# Activer l'environnement
if [ ! -d "venv" ]; then
    echo "📌 Création de l'environnement virtuel..."
    python3 -m venv venv
fi

source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

# Installer les dépendances
pip install -q -r requirements.txt >/dev/null 2>&1

# Initialiser la BD si elle n'existe pas
if [ ! -f "emploi_temps_dev.db" ]; then
    echo "📌 Initialisation de la base de données..."
    python3 init_db.py
fi

# Démarrer l'application sur le port spécifié
echo ""
echo "🚀 Démarrage de l'application sur le port $PORT..."
echo "📍 Accédez à l'application via: http://localhost:$PORT"
echo "🛑 Appuyez sur Ctrl+C pour arrêter"
echo ""

export FLASK_PORT=$PORT
python3 run.py --port $PORT
