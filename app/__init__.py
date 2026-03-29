import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.models import db
from config import get_config

def create_app(config_name='development'):
    """Fabrique pour créer l'application Flask"""
    app = Flask(__name__)
    
    # Configuration
    config = get_config(config_name)
    app.config.from_object(config)
    
    # Initialiser la base de données
    db.init_app(app)
    
    # Créer les tables
    with app.app_context():
        db.create_all()
    
    # Enregistrer les blueprints
    from app.routes import main_bp, formation_bp, module_bp, enseignant_bp, affectation_bp, seance_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(formation_bp, url_prefix='/formation')
    app.register_blueprint(module_bp, url_prefix='/module')
    app.register_blueprint(enseignant_bp, url_prefix='/enseignant')
    app.register_blueprint(affectation_bp, url_prefix='/affectation')
    app.register_blueprint(seance_bp, url_prefix='/seance')
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
