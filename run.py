#!/usr/bin/env python3
"""
Application de Gestion d'Emploi du Temps
Lanceur principal
"""

from app import create_app
import os
import sys

if __name__ == '__main__':
    # Déterminer l'environnement
    env = os.getenv('FLASK_ENV', 'development')
    
    # Déterminer le port (argument CLI ou variable d'environnement ou défaut)
    port = 5000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except (ValueError, IndexError):
            port = int(os.getenv('FLASK_PORT', 5000))
    else:
        port = int(os.getenv('FLASK_PORT', 5000))
    
    # Créer l'application
    app = create_app(config_name=env)
    
    # Lancer le serveur
    print(f"Démarrage de l'application en mode {env}...")
    print(f"Accédez à l'application via: http://localhost:{port}")
    app.run(debug=(env == 'development'), host='0.0.0.0', port=port)
