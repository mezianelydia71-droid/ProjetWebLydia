#!/usr/bin/env python3
"""
Script de test pour vérifier que tout fonctionne correctement
"""

import os
import sys

# Ajouter le répertoire courant au chemin
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Tester les imports"""
    print("🧪 Test des imports...")
    try:
        from app import create_app
        print("  ✅ Flask app")
        
        from app.models import db, Formation, Module, Enseignant, Affectation, Seance
        print("  ✅ Modèles")
        
        from app.forms import FormationForm, ModuleForm
        print("  ✅ Formulaires")
        
        from app.routes import main_bp, formation_bp
        print("  ✅ Routes")
        
        return True
    except ImportError as e:
        print(f"  ❌ Erreur d'import: {e}")
        return False


def test_database():
    """Tester la base de données"""
    print("\n🧪 Test de la base de données...")
    try:
        from app import create_app
        from app.models import db, Formation
        
        app = create_app('testing')
        
        with app.app_context():
            # Créer les tables
            db.create_all()
            print("  ✅ Tables créées")
            
            # Tester l'insertion
            formation = Formation(
                nom="Test Formation",
                nb_groupes_td=2,
                nb_groupes_tp=3
            )
            db.session.add(formation)
            db.session.commit()
            print("  ✅ Insertion réussie")
            
            # Tester la lecture
            result = Formation.query.filter_by(nom="Test Formation").first()
            if result:
                print("  ✅ Lecture réussie")
                return True
            else:
                print("  ❌ Lecture échouée")
                return False
            
    except Exception as e:
        print(f"  ❌ Erreur: {e}")
        return False


def test_app_creation():
    """Tester la création de l'app"""
    print("\n🧪 Test de création de l'application...")
    try:
        from app import create_app
        
        app = create_app('development')
        print("  ✅ Application créée")
        
        # Tester le contexte
        with app.app_context():
            print("  ✅ Contexte d'application fonctionnel")
            return True
            
    except Exception as e:
        print(f"  ❌ Erreur: {e}")
        return False


def main():
    print("="*50)
    print("   Tests de l'Application d'Emploi du Temps")
    print("="*50)
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Application", test_app_creation()))
    results.append(("Base de données", test_database()))
    
    print("\n" + "="*50)
    print("   RÉSUMÉ DES TESTS")
    print("="*50)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    print("="*50)
    if all_passed:
        print("✅ Tous les tests sont passés!")
        print("\nVous pouvez maintenant:")
        print("1. Initialiser la BD: python init_db.py")
        print("2. Lancer l'app: python run.py")
        return 0
    else:
        print("❌ Certains tests ont échoué!")
        print("\nVérifiez que:")
        print("- Les dépendances sont installées: pip install -r requirements.txt")
        print("- Python 3.8+ est utilisé")
        return 1


if __name__ == '__main__':
    sys.exit(main())
