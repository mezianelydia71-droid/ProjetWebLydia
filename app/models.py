from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Formation(db.Model):
    """Modèle pour une formation"""
    __tablename__ = 'formation'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(200), nullable=False, unique=True)
    nb_groupes_td = db.Column(db.Integer, default=1, nullable=False)
    nb_groupes_tp = db.Column(db.Integer, default=1, nullable=False)
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    modules = db.relationship('Module', backref='formation', lazy=True, cascade='all, delete-orphan')
    enseignants = db.relationship('Enseignant', backref='formation', lazy=True, cascade='all, delete-orphan')
    seances = db.relationship('Seance', backref='formation', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Formation {self.nom}>'


class Module(db.Model):
    """Modèle pour un module/unité d'enseignement"""
    __tablename__ = 'module'
    
    id = db.Column(db.Integer, primary_key=True)
    formation_id = db.Column(db.Integer, db.ForeignKey('formation.id'), nullable=False)
    code = db.Column(db.String(50), nullable=False)
    libelle = db.Column(db.String(200), nullable=False)
    heures_cm = db.Column(db.Float, default=0, nullable=False)
    heures_td = db.Column(db.Float, default=0, nullable=False)
    heures_tp = db.Column(db.Float, default=0, nullable=False)
    
    # Relationships
    affectations = db.relationship('Affectation', backref='module', lazy=True, cascade='all, delete-orphan')
    seances = db.relationship('Seance', backref='module', lazy=True, cascade='all, delete-orphan')
    
    __table_args__ = (db.UniqueConstraint('formation_id', 'code', name='uq_formation_code'),)
    
    def __repr__(self):
        return f'<Module {self.code}>'
    
    def total_heures(self):
        """Retourne le total des heures prévues"""
        return self.heures_cm + self.heures_td + self.heures_tp
    
    def heures_placees(self, type_seance=None):
        """Retourne le total des heures placées"""
        query = Seance.query.filter_by(module_id=self.id)
        if type_seance:
            query = query.filter_by(type_seance=type_seance)
        return sum(s.duree for s in query.all())
    
    def heures_placees_par_type(self):
        """Retourne les heures placées par type de séance"""
        return {
            'CM': self.heures_placees('CM'),
            'TD': self.heures_placees('TD'),
            'TP': self.heures_placees('TP')
        }


class Enseignant(db.Model):
    """Modèle pour un enseignant"""
    __tablename__ = 'enseignant'
    
    id = db.Column(db.Integer, primary_key=True)
    formation_id = db.Column(db.Integer, db.ForeignKey('formation.id'), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    prenom = db.Column(db.String(100), nullable=False)
    
    # Relationships
    affectations = db.relationship('Affectation', backref='enseignant', lazy=True, cascade='all, delete-orphan')
    seances = db.relationship('Seance', backref='enseignant', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Enseignant {self.prenom} {self.nom}>'
    
    def nom_complet(self):
        return f'{self.prenom} {self.nom}'


class Affectation(db.Model):
    """Modèle pour l'affectation d'heures d'un enseignant à un module"""
    __tablename__ = 'affectation'
    
    id = db.Column(db.Integer, primary_key=True)
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'), nullable=False)
    enseignant_id = db.Column(db.Integer, db.ForeignKey('enseignant.id'), nullable=False)
    heures_cm = db.Column(db.Float, default=0, nullable=False)
    heures_td = db.Column(db.Float, default=0, nullable=False)
    heures_tp = db.Column(db.Float, default=0, nullable=False)
    
    __table_args__ = (db.UniqueConstraint('module_id', 'enseignant_id', name='uq_module_enseignant'),)
    
    def __repr__(self):
        return f'<Affectation {self.module_id} - {self.enseignant_id}>'
    
    def total_heures(self):
        """Retourne le total des heures affectées"""
        return self.heures_cm + self.heures_td + self.heures_tp


class Seance(db.Model):
    """Modèle pour une séance de cours"""
    __tablename__ = 'seance'
    
    id = db.Column(db.Integer, primary_key=True)
    formation_id = db.Column(db.Integer, db.ForeignKey('formation.id'), nullable=False)
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'), nullable=False)
    enseignant_id = db.Column(db.Integer, db.ForeignKey('enseignant.id'), nullable=False)
    type_seance = db.Column(db.String(2), nullable=False)  # CM, TD, TP
    date = db.Column(db.Date, nullable=False)
    heure_debut = db.Column(db.Time, nullable=False)
    duree = db.Column(db.Float, nullable=False)  # en heures
    groupe_td = db.Column(db.Integer)  # Numéro du groupe TD
    groupe_tp = db.Column(db.Integer)  # Numéro du groupe TP
    description = db.Column(db.String(500))
    date_creation = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Seance {self.type_seance} {self.date}>'
    
    def heure_fin(self):
        """Calcule l'heure de fin"""
        from datetime import timedelta, datetime as dt
        dt_debut = dt.combine(self.date, self.heure_debut)
        dt_fin = dt_debut + timedelta(hours=self.duree)
        return dt_fin.time()
    
    def depasse_quota(self):
        """Vérifie si cette séance dépasse le quota du module"""
        heures_placees = Seance.query.filter(
            Seance.module_id == self.module_id,
            Seance.type_seance == self.type_seance,
            Seance.id != self.id
        ).all()
        
        total_placed = sum(s.duree for s in heures_placees) + self.duree
        
        heures_prevues = {
            'CM': self.module.heures_cm,
            'TD': self.module.heures_td,
            'TP': self.module.heures_tp
        }
        
        return total_placed > heures_prevues.get(self.type_seance, 0)
