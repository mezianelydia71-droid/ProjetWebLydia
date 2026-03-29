#!/usr/bin/env python3
"""
Script pour initialiser la base de données avec des données d'exemple
"""

import os
import sys
from datetime import datetime, timedelta

# Ajouter le répertoire courant au chemin
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from app.models import db, Formation, Module, Enseignant, Affectation, Seance

def init_database():
    """Initialise la base de données avec des données d'exemple"""
    
    app = create_app('development')
    
    with app.app_context():
        # Supprimer les tables existantes et les recréer
        print("Suppression des tables existantes...")
        db.drop_all()
        
        print("Création des tables...")
        db.create_all()
        
        # Créer une formation d'exemple
        print("\n📚 Création de la formation...")
        formation = Formation(
            nom='BUT Informatique - 1ère Année',
            nb_groupes_td=2,
            nb_groupes_tp=4
        )
        db.session.add(formation)
        db.session.flush()
        
        # Créer des modules
        print("📦 Création des modules...")
        modules_data = [
            {
                'code': 'ALG101',
                'libelle': 'Algorithme et Programmation I',
                'heures_cm': 20,
                'heures_td': 20,
                'heures_tp': 30
            },
            {
                'code': 'SYS101',
                'libelle': 'Système d\'exploitation',
                'heures_cm': 15,
                'heures_td': 15,
                'heures_tp': 20
            },
            {
                'code': 'BD101',
                'libelle': 'Bases de Données',
                'heures_cm': 18,
                'heures_td': 18,
                'heures_tp': 24
            },
            {
                'code': 'WEB101',
                'libelle': 'Développement Web',
                'heures_cm': 12,
                'heures_td': 12,
                'heures_tp': 28
            }
        ]
        
        modules = []
        for mod_data in modules_data:
            module = Module(
                formation_id=formation.id,
                code=mod_data['code'],
                libelle=mod_data['libelle'],
                heures_cm=mod_data['heures_cm'],
                heures_td=mod_data['heures_td'],
                heures_tp=mod_data['heures_tp']
            )
            db.session.add(module)
            modules.append(module)
        db.session.flush()
        
        # Créer des enseignants
        print("👨‍🏫 Création des enseignants...")
        enseignants_data = [
            {'nom': 'Dupont', 'prenom': 'Jean'},
            {'nom': 'Martin', 'prenom': 'Marie'},
            {'nom': 'Durand', 'prenom': 'Pierre'},
            {'nom': 'Bernard', 'prenom': 'Sophie'},
            {'nom': 'Thomas', 'prenom': 'Luc'},
            {'nom': 'Robert', 'prenom': 'Anne'}
        ]
        
        enseignants = []
        for ens_data in enseignants_data:
            enseignant = Enseignant(
                formation_id=formation.id,
                nom=ens_data['nom'],
                prenom=ens_data['prenom']
            )
            db.session.add(enseignant)
            enseignants.append(enseignant)
        db.session.flush()
        
        # Créer des affectations
        print("📋 Création des affectations...")
        affectations_data = [
            # Module ALG101
            {'module': 0, 'enseignant': 0, 'cm': 10, 'td': 20, 'tp': 0},
            {'module': 0, 'enseignant': 1, 'cm': 10, 'td': 0, 'tp': 30},
            # Module SYS101
            {'module': 1, 'enseignant': 2, 'cm': 15, 'td': 15, 'tp': 0},
            {'module': 1, 'enseignant': 3, 'cm': 0, 'td': 0, 'tp': 20},
            # Module BD101
            {'module': 2, 'enseignant': 1, 'cm': 18, 'td': 18, 'tp': 0},
            {'module': 2, 'enseignant': 4, 'cm': 0, 'td': 0, 'tp': 24},
            # Module WEB101
            {'module': 3, 'enseignant': 5, 'cm': 12, 'td': 12, 'tp': 28},
        ]
        
        for aff_data in affectations_data:
            affectation = Affectation(
                module_id=modules[aff_data['module']].id,
                enseignant_id=enseignants[aff_data['enseignant']].id,
                heures_cm=aff_data['cm'],
                heures_td=aff_data['td'],
                heures_tp=aff_data['tp']
            )
            db.session.add(affectation)
        db.session.flush()
        
        # Créer des séances
        print("📅 Création des séances...")
        today = datetime.now()
        
        seances_data = [
            # ALG101 - CM
            {'module': 0, 'enseignant': 0, 'type': 'CM', 'offset_days': 1, 'heure': '08:00', 'duree': 2},
            {'module': 0, 'enseignant': 0, 'type': 'CM', 'offset_days': 3, 'heure': '08:00', 'duree': 2},
            {'module': 0, 'enseignant': 0, 'type': 'CM', 'offset_days': 8, 'heure': '08:00', 'duree': 2},
            # ALG101 - TD
            {'module': 0, 'enseignant': 1, 'type': 'TD', 'offset_days': 2, 'heure': '10:15', 'duree': 1.5, 'groupe_td': 1},
            {'module': 0, 'enseignant': 1, 'type': 'TD', 'offset_days': 2, 'heure': '12:00', 'duree': 1.5, 'groupe_td': 2},
            {'module': 0, 'enseignant': 1, 'type': 'TD', 'offset_days': 4, 'heure': '10:15', 'duree': 1.5, 'groupe_td': 1},
            # ALG101 - TP
            {'module': 0, 'enseignant': 1, 'type': 'TP', 'offset_days': 5, 'heure': '14:00', 'duree': 2, 'groupe_tp': 1},
            {'module': 0, 'enseignant': 1, 'type': 'TP', 'offset_days': 5, 'heure': '16:30', 'duree': 2, 'groupe_tp': 2},
            {'module': 0, 'enseignant': 1, 'type': 'TP', 'offset_days': 6, 'heure': '08:00', 'duree': 2, 'groupe_tp': 3},
            {'module': 0, 'enseignant': 1, 'type': 'TP', 'offset_days': 6, 'heure': '10:30', 'duree': 2, 'groupe_tp': 4},
            
            # SYS101 - CM
            {'module': 1, 'enseignant': 2, 'type': 'CM', 'offset_days': 1, 'heure': '10:15', 'duree': 1.5},
            {'module': 1, 'enseignant': 2, 'type': 'CM', 'offset_days': 4, 'heure': '10:15', 'duree': 1.5},
            # SYS101 - TD
            {'module': 1, 'enseignant': 2, 'type': 'TD', 'offset_days': 2, 'heure': '14:00', 'duree': 1.5, 'groupe_td': 1},
            {'module': 1, 'enseignant': 2, 'type': 'TD', 'offset_days': 3, 'heure': '14:00', 'duree': 1.5, 'groupe_td': 2},
            # SYS101 - TP
            {'module': 1, 'enseignant': 3, 'type': 'TP', 'offset_days': 7, 'heure': '08:00', 'duree': 2, 'groupe_tp': 1},
            {'module': 1, 'enseignant': 3, 'type': 'TP', 'offset_days': 7, 'heure': '10:30', 'duree': 2, 'groupe_tp': 2},
            
            # BD101 - CM
            {'module': 2, 'enseignant': 1, 'type': 'CM', 'offset_days': 9, 'heure': '08:00', 'duree': 2},
            # BD101 - TD
            {'module': 2, 'enseignant': 1, 'type': 'TD', 'offset_days': 10, 'heure': '10:15', 'duree': 1.5, 'groupe_td': 1},
            # BD101 - TP
            {'module': 2, 'enseignant': 4, 'type': 'TP', 'offset_days': 11, 'heure': '14:00', 'duree': 2, 'groupe_tp': 1},
            
            # WEB101 - CM
            {'module': 3, 'enseignant': 5, 'type': 'CM', 'offset_days': 2, 'heure': '08:00', 'duree': 1.5},
            # WEB101 - TP
            {'module': 3, 'enseignant': 5, 'type': 'TP', 'offset_days': 5, 'heure': '09:00', 'duree': 2, 'groupe_tp': 1},
        ]
        
        for seance_data in seances_data:
            date = today + timedelta(days=seance_data['offset_days'])
            heure_parts = seance_data['heure'].split(':')
            
            seance = Seance(
                formation_id=formation.id,
                module_id=modules[seance_data['module']].id,
                enseignant_id=enseignants[seance_data['enseignant']].id,
                type_seance=seance_data['type'],
                date=date.date(),
                heure_debut=datetime.strptime(seance_data['heure'], '%H:%M').time(),
                duree=seance_data['duree'],
                groupe_td=seance_data.get('groupe_td'),
                groupe_tp=seance_data.get('groupe_tp'),
                description=f"{seance_data['type']} - {modules[seance_data['module']].code}"
            )
            db.session.add(seance)
        
        # Valider et commiter
        print("\n💾 Sauvegarde des données...")
        db.session.commit()
        
        print("\n✅ Base de données initialisée avec succès!")
        print(f"\n📊 Statistiques:")
        print(f"  - Formations: {Formation.query.count()}")
        print(f"  - Modules: {Module.query.count()}")
        print(f"  - Enseignants: {Enseignant.query.count()}")
        print(f"  - Affectations: {Affectation.query.count()}")
        print(f"  - Séances: {Seance.query.count()}")

if __name__ == '__main__':
    init_database()
