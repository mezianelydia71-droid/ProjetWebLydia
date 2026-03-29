from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.models import db, Formation, Module, Enseignant, Affectation, Seance
from app.forms import (FormationForm, ModuleForm, EnseignantForm, 
                       AffectationForm, SeanceForm)
from sqlalchemy import func
from datetime import datetime, timedelta

# Blueprints
main_bp = Blueprint('main', __name__)
formation_bp = Blueprint('formation', __name__)
module_bp = Blueprint('module', __name__)
enseignant_bp = Blueprint('enseignant', __name__)
affectation_bp = Blueprint('affectation', __name__)
seance_bp = Blueprint('seance', __name__)


# ==================== ROUTES PRINCIPALES ====================

@main_bp.route('/')
def index():
    """Page d'accueil"""
    formations = Formation.query.all()
    return render_template('index.html', formations=formations)


# ==================== ROUTES FORMATION ====================

@formation_bp.route('/new', methods=['GET', 'POST'])
def new_formation():
    """Créer une nouvelle formation"""
    form = FormationForm()
    if form.validate_on_submit():
        # Vérifier si la formation existe déjà
        existing = Formation.query.filter_by(nom=form.nom.data).first()
        if existing:
            flash(f'La formation "{form.nom.data}" existe déjà.', 'danger')
        else:
            formation = Formation(
                nom=form.nom.data,
                nb_groupes_td=form.nb_groupes_td.data,
                nb_groupes_tp=form.nb_groupes_tp.data
            )
            db.session.add(formation)
            db.session.commit()
            flash(f'Formation "{formation.nom}" créée avec succès!', 'success')
            return redirect(url_for('main.index'))
    
    return render_template('formation/new.html', form=form)


@formation_bp.route('/<int:formation_id>', methods=['GET'])
def view_formation(formation_id):
    """Voir les détails d'une formation"""
    formation = Formation.query.get_or_404(formation_id)
    modules = Module.query.filter_by(formation_id=formation_id).all()
    enseignants = Enseignant.query.filter_by(formation_id=formation_id).all()
    seances = Seance.query.filter_by(formation_id=formation_id).all()
    
    return render_template('formation/view.html', 
                         formation=formation,
                         modules=modules,
                         enseignants=enseignants,
                         seances=seances)


@formation_bp.route('/<int:formation_id>/edit', methods=['GET', 'POST'])
def edit_formation(formation_id):
    """Modifier une formation"""
    formation = Formation.query.get_or_404(formation_id)
    form = FormationForm()
    
    if form.validate_on_submit():
        formation.nom = form.nom.data
        formation.nb_groupes_td = form.nb_groupes_td.data
        formation.nb_groupes_tp = form.nb_groupes_tp.data
        db.session.commit()
        flash('Formation mise à jour avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=formation.id))
    elif request.method == 'GET':
        form.nom.data = formation.nom
        form.nb_groupes_td.data = formation.nb_groupes_td
        form.nb_groupes_tp.data = formation.nb_groupes_tp
    
    return render_template('formation/edit.html', form=form, formation=formation)


@formation_bp.route('/<int:formation_id>/delete', methods=['POST'])
def delete_formation(formation_id):
    """Supprimer une formation"""
    formation = Formation.query.get_or_404(formation_id)
    nom = formation.nom
    db.session.delete(formation)
    db.session.commit()
    flash(f'Formation "{nom}" supprimée avec succès!', 'success')
    return redirect(url_for('main.index'))


# ==================== ROUTES MODULE ====================

@module_bp.route('/<int:formation_id>/new', methods=['GET', 'POST'])
def new_module(formation_id):
    """Créer un nouveau module"""
    formation = Formation.query.get_or_404(formation_id)
    form = ModuleForm()
    
    if form.validate_on_submit():
        existing = Module.query.filter_by(
            formation_id=formation_id,
            code=form.code.data
        ).first()
        
        if existing:
            flash(f'Un module avec le code "{form.code.data}" existe déjà.', 'danger')
        else:
            module = Module(
                formation_id=formation_id,
                code=form.code.data,
                libelle=form.libelle.data,
                heures_cm=form.heures_cm.data,
                heures_td=form.heures_td.data,
                heures_tp=form.heures_tp.data
            )
            db.session.add(module)
            db.session.commit()
            flash(f'Module "{module.code}" créé avec succès!', 'success')
            return redirect(url_for('formation.view_formation', formation_id=formation_id))
    
    return render_template('module/new.html', form=form, formation=formation)


@module_bp.route('/<int:module_id>/edit', methods=['GET', 'POST'])
def edit_module(module_id):
    """Modifier un module"""
    module = Module.query.get_or_404(module_id)
    form = ModuleForm()
    
    if form.validate_on_submit():
        module.code = form.code.data
        module.libelle = form.libelle.data
        module.heures_cm = form.heures_cm.data
        module.heures_td = form.heures_td.data
        module.heures_tp = form.heures_tp.data
        db.session.commit()
        flash('Module mis à jour avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=module.formation_id))
    elif request.method == 'GET':
        form.code.data = module.code
        form.libelle.data = module.libelle
        form.heures_cm.data = module.heures_cm
        form.heures_td.data = module.heures_td
        form.heures_tp.data = module.heures_tp
    
    return render_template('module/edit.html', form=form, module=module)


@module_bp.route('/<int:module_id>/delete', methods=['POST'])
def delete_module(module_id):
    """Supprimer un module"""
    module = Module.query.get_or_404(module_id)
    formation_id = module.formation_id
    code = module.code
    db.session.delete(module)
    db.session.commit()
    flash(f'Module "{code}" supprimé avec succès!', 'success')
    return redirect(url_for('formation.view_formation', formation_id=formation_id))


@module_bp.route('/<int:module_id>', methods=['GET'])
def view_module(module_id):
    """Voir les détails d'un module"""
    module = Module.query.get_or_404(module_id)
    affectations = Affectation.query.filter_by(module_id=module_id).all()
    seances = Seance.query.filter_by(module_id=module_id).all()
    
    return render_template('module/view.html',
                         module=module,
                         affectations=affectations,
                         seances=seances)


# ==================== ROUTES ENSEIGNANT ====================

@enseignant_bp.route('/<int:formation_id>/new', methods=['GET', 'POST'])
def new_enseignant(formation_id):
    """Créer un nouvel enseignant"""
    formation = Formation.query.get_or_404(formation_id)
    form = EnseignantForm()
    
    if form.validate_on_submit():
        enseignant = Enseignant(
            formation_id=formation_id,
            nom=form.nom.data,
            prenom=form.prenom.data
        )
        db.session.add(enseignant)
        db.session.commit()
        flash(f'Enseignant "{enseignant.nom_complet()}" créé avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=formation_id))
    
    return render_template('enseignant/new.html', form=form, formation=formation)


@enseignant_bp.route('/<int:enseignant_id>/edit', methods=['GET', 'POST'])
def edit_enseignant(enseignant_id):
    """Modifier un enseignant"""
    enseignant = Enseignant.query.get_or_404(enseignant_id)
    form = EnseignantForm()
    
    if form.validate_on_submit():
        enseignant.nom = form.nom.data
        enseignant.prenom = form.prenom.data
        db.session.commit()
        flash('Enseignant mis à jour avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=enseignant.formation_id))
    elif request.method == 'GET':
        form.nom.data = enseignant.nom
        form.prenom.data = enseignant.prenom
    
    return render_template('enseignant/edit.html', form=form, enseignant=enseignant)


@enseignant_bp.route('/<int:enseignant_id>/delete', methods=['POST'])
def delete_enseignant(enseignant_id):
    """Supprimer un enseignant"""
    enseignant = Enseignant.query.get_or_404(enseignant_id)
    formation_id = enseignant.formation_id
    nom_complet = enseignant.nom_complet()
    db.session.delete(enseignant)
    db.session.commit()
    flash(f'Enseignant "{nom_complet}" supprimé avec succès!', 'success')
    return redirect(url_for('formation.view_formation', formation_id=formation_id))


# ==================== ROUTES AFFECTATION ====================

@affectation_bp.route('/<int:module_id>/new', methods=['GET', 'POST'])
def new_affectation(module_id):
    """Affecter des heures d'un enseignant à un module"""
    module = Module.query.get_or_404(module_id)
    form = AffectationForm(formation_id=module.formation_id)
    
    if form.validate_on_submit():
        existing = Affectation.query.filter_by(
            module_id=module_id,
            enseignant_id=form.enseignant_id.data
        ).first()
        
        if existing:
            # Mettre à jour l'affectation existante
            existing.heures_cm = form.heures_cm.data
            existing.heures_td = form.heures_td.data
            existing.heures_tp = form.heures_tp.data
            db.session.commit()
            flash('Affectation mise à jour avec succès!', 'success')
        else:
            # Créer une nouvelle affectation
            affectation = Affectation(
                module_id=module_id,
                enseignant_id=form.enseignant_id.data,
                heures_cm=form.heures_cm.data,
                heures_td=form.heures_td.data,
                heures_tp=form.heures_tp.data
            )
            db.session.add(affectation)
            db.session.commit()
            flash('Affectation créée avec succès!', 'success')
        
        return redirect(url_for('module.view_module', module_id=module_id))
    
    return render_template('affectation/new.html', form=form, module=module)


@affectation_bp.route('/<int:affectation_id>/delete', methods=['POST'])
def delete_affectation(affectation_id):
    """Supprimer une affectation"""
    affectation = Affectation.query.get_or_404(affectation_id)
    module_id = affectation.module_id
    db.session.delete(affectation)
    db.session.commit()
    flash('Affectation supprimée avec succès!', 'success')
    return redirect(url_for('module.view_module', module_id=module_id))


# ==================== ROUTES SEANCE ====================

@seance_bp.route('/<int:formation_id>/new', methods=['GET', 'POST'])
def new_seance(formation_id):
    """Planifier une nouvelle séance"""
    formation = Formation.query.get_or_404(formation_id)
    form = SeanceForm(formation_id=formation_id)
    
    if form.validate_on_submit():
        seance = Seance(
            formation_id=formation_id,
            module_id=form.module_id.data,
            enseignant_id=form.enseignant_id.data,
            type_seance=form.type_seance.data,
            date=form.date.data,
            heure_debut=form.heure_debut.data,
            duree=form.duree.data,
            groupe_td=form.groupe_td.data if form.type_seance.data == 'TD' else None,
            groupe_tp=form.groupe_tp.data if form.type_seance.data == 'TP' else None,
            description=form.description.data
        )
        
        # Vérifier si cela dépasse le quota
        if seance.depasse_quota():
            module = Module.query.get(form.module_id.data)
            heures_prevues = {
                'CM': module.heures_cm,
                'TD': module.heures_td,
                'TP': module.heures_tp
            }[form.type_seance.data]
            flash(f'⚠️ ATTENTION: Cet ajout dépasse le quota prévu! '
                  f'Prévu: {heures_prevues}h, Placé après: {seance.duree + seance.module.heures_placees(form.type_seance.data)}h',
                  'warning')
        
        db.session.add(seance)
        db.session.commit()
        flash('Séance planifiée avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=formation_id))
    
    return render_template('seance/new.html', form=form, formation=formation)


@seance_bp.route('/<int:seance_id>/edit', methods=['GET', 'POST'])
def edit_seance(seance_id):
    """Modifier une séance"""
    seance = Seance.query.get_or_404(seance_id)
    form = SeanceForm(formation_id=seance.formation_id)
    
    if form.validate_on_submit():
        seance.module_id = form.module_id.data
        seance.enseignant_id = form.enseignant_id.data
        seance.type_seance = form.type_seance.data
        seance.date = form.date.data
        seance.heure_debut = form.heure_debut.data
        seance.duree = form.duree.data
        seance.groupe_td = form.groupe_td.data if form.type_seance.data == 'TD' else None
        seance.groupe_tp = form.groupe_tp.data if form.type_seance.data == 'TP' else None
        seance.description = form.description.data
        
        db.session.commit()
        flash('Séance mise à jour avec succès!', 'success')
        return redirect(url_for('formation.view_formation', formation_id=seance.formation_id))
    elif request.method == 'GET':
        form.module_id.data = seance.module_id
        form.enseignant_id.data = seance.enseignant_id
        form.type_seance.data = seance.type_seance
        form.date.data = seance.date
        form.heure_debut.data = seance.heure_debut
        form.duree.data = seance.duree
        form.groupe_td.data = seance.groupe_td
        form.groupe_tp.data = seance.groupe_tp
        form.description.data = seance.description
    
    return render_template('seance/edit.html', form=form, seance=seance)


@seance_bp.route('/<int:seance_id>/delete', methods=['POST'])
def delete_seance(seance_id):
    """Supprimer une séance"""
    seance = Seance.query.get_or_404(seance_id)
    formation_id = seance.formation_id
    db.session.delete(seance)
    db.session.commit()
    flash('Séance supprimée avec succès!', 'success')
    return redirect(url_for('formation.view_formation', formation_id=formation_id))


@seance_bp.route('/<int:formation_id>/planning')
def planning(formation_id):
    """Afficher le planning"""
    formation = Formation.query.get_or_404(formation_id)
    seances = Seance.query.filter_by(formation_id=formation_id).order_by(Seance.date, Seance.heure_debut).all()
    
    return render_template('seance/planning.html', formation=formation, seances=seances)


@seance_bp.route('/<int:formation_id>/planning-print')
def planning_print(formation_id):
    """Version imprimable du planning"""
    from datetime import datetime
    formation = Formation.query.get_or_404(formation_id)
    seances = Seance.query.filter_by(formation_id=formation_id).order_by(Seance.date, Seance.heure_debut).all()
    
    return render_template('seance/planning_print.html', formation=formation, seances=seances, now=datetime.now())


# ==================== ROUTES API ====================

@formation_bp.route('/<int:formation_id>/api/resume')
def api_resume_formation(formation_id):
    """API pour obtenir le résumé d'une formation"""
    formation = Formation.query.get_or_404(formation_id)
    modules = Module.query.filter_by(formation_id=formation_id).all()
    
    resume = {
        'id': formation.id,
        'nom': formation.nom,
        'nb_modules': len(modules),
        'nb_enseignants': len(Enseignant.query.filter_by(formation_id=formation_id).all()),
        'nb_seances': len(Seance.query.filter_by(formation_id=formation_id).all()),
        'modules': []
    }
    
    for module in modules:
        heures_placees = module.heures_placees_par_type()
        resume['modules'].append({
            'id': module.id,
            'code': module.code,
            'heures_prevues': {
                'CM': module.heures_cm,
                'TD': module.heures_td,
                'TP': module.heures_tp
            },
            'heures_placees': heures_placees,
            'pourcentage_cm': int((heures_placees['CM'] / module.heures_cm * 100) if module.heures_cm > 0 else 0),
            'pourcentage_td': int((heures_placees['TD'] / module.heures_td * 100) if module.heures_td > 0 else 0),
            'pourcentage_tp': int((heures_placees['TP'] / module.heures_tp * 100) if module.heures_tp > 0 else 0)
        })
    
    return jsonify(resume)
