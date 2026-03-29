from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, SelectField, TimeField, DateField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, NumberRange, ValidationError, Optional
from app.models import db, Module, Enseignant, Affectation


class FormationForm(FlaskForm):
    """Formulaire pour créer/modifier une formation"""
    nom = StringField('Nom de la formation', 
                     validators=[DataRequired(), Length(min=3, max=200)])
    nb_groupes_td = IntegerField('Nombre de groupes TD', 
                                validators=[DataRequired(), NumberRange(min=1)])
    nb_groupes_tp = IntegerField('Nombre de groupes TP', 
                                validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField('Enregistrer')


class ModuleForm(FlaskForm):
    """Formulaire pour créer/modifier un module"""
    code = StringField('Code du module', 
                      validators=[DataRequired(), Length(min=1, max=50)])
    libelle = StringField('Libellé du module', 
                         validators=[DataRequired(), Length(min=3, max=200)])
    heures_cm = FloatField('Heures CM', 
                          validators=[DataRequired(), NumberRange(min=0)])
    heures_td = FloatField('Heures TD', 
                          validators=[DataRequired(), NumberRange(min=0)])
    heures_tp = FloatField('Heures TP', 
                          validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Enregistrer')


class EnseignantForm(FlaskForm):
    """Formulaire pour créer/modifier un enseignant"""
    nom = StringField('Nom', 
                     validators=[DataRequired(), Length(min=1, max=100)])
    prenom = StringField('Prénom', 
                        validators=[DataRequired(), Length(min=1, max=100)])
    submit = SubmitField('Enregistrer')


class AffectationForm(FlaskForm):
    """Formulaire pour affecter des heures d'un enseignant à un module"""
    enseignant_id = SelectField('Enseignant', 
                               validators=[DataRequired()],
                               coerce=int)
    heures_cm = FloatField('Heures CM', 
                          validators=[DataRequired(), NumberRange(min=0)])
    heures_td = FloatField('Heures TD', 
                          validators=[DataRequired(), NumberRange(min=0)])
    heures_tp = FloatField('Heures TP', 
                          validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Affecter')
    
    def __init__(self, formation_id=None, *args, **kwargs):
        super(AffectationForm, self).__init__(*args, **kwargs)
        if formation_id:
            enseignants = Enseignant.query.filter_by(formation_id=formation_id).all()
            self.enseignant_id.choices = [(e.id, e.nom_complet()) for e in enseignants]
        else:
            self.enseignant_id.choices = []


class SeanceForm(FlaskForm):
    """Formulaire pour créer/modifier une séance"""
    module_id = SelectField('Module', 
                           validators=[DataRequired()],
                           coerce=int)
    enseignant_id = SelectField('Enseignant', 
                               validators=[DataRequired()],
                               coerce=int)
    type_seance = SelectField('Type de séance',
                             validators=[DataRequired()],
                             choices=[('CM', 'Cours Magistral'),
                                     ('TD', 'Travaux Dirigés'),
                                     ('TP', 'Travaux Pratiques')])
    date = DateField('Date', 
                    validators=[DataRequired()])
    heure_debut = TimeField('Heure de début', 
                           validators=[DataRequired()])
    duree = FloatField('Durée (en heures)', 
                      validators=[DataRequired(), NumberRange(min=0.5, max=8)])
    groupe_td = IntegerField('Groupe TD', 
                            validators=[Optional(), NumberRange(min=1)])
    groupe_tp = IntegerField('Groupe TP', 
                            validators=[Optional(), NumberRange(min=1)])
    description = TextAreaField('Description', 
                               validators=[Optional(), Length(max=500)])
    submit = SubmitField('Planifier')
    
    def __init__(self, formation_id=None, *args, **kwargs):
        super(SeanceForm, self).__init__(*args, **kwargs)
        if formation_id:
            modules = Module.query.filter_by(formation_id=formation_id).all()
            self.module_id.choices = [(m.id, f"{m.code} - {m.libelle}") for m in modules]
            
            enseignants = Enseignant.query.filter_by(formation_id=formation_id).all()
            self.enseignant_id.choices = [(e.id, e.nom_complet()) for e in enseignants]
        else:
            self.module_id.choices = []
            self.enseignant_id.choices = []
