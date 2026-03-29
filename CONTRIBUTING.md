# 🤝 Contribuer à Gestion d'Emploi du Temps

Merci d'intérêt pour contribuer à ce projet ! Ce document décrit comment participer.

## 🎯 Principes de Contribution

1. **Code de Conduite** - Soyez respectueux et inclusif
2. **Qualité Code** - Suivez PEP 8 et les conventions du projet
3. **Tests** - Assurez-vous que les tests passent
4. **Documentation** - Documentez les nouvelles fonctionnalités
5. **Commits Clairs** - Messages de commit descriptifs

## 🔀 Workflow de Contribution

### 1. Forker le Dépôt
```bash
# Cliquez sur "Fork" sur GitHub
git clone https://github.com/votre-username/ProjetWebLydia.git
cd ProjetWebLydia
```

### 2. Créer une Branche
```bash
git checkout -b feature/ma-nouvelle-fonctionnalite
# ou pour les bugfixes:
git checkout -b fix/mon-bugfix
```

### 3. Faire les Changements
```bash
# Éditer les fichiers
# Tester localement
python test.py
python run.py
```

### 4. Commit & Push
```bash
git add .
git commit -m "feat: ajouter ma nouvelle fonctionnalité"
git push origin feature/ma-nouvelle-fonctionnalite
```

### 5. Ouvrir une Pull Request
- Aller sur GitHub
- Cliquer "Compare & pull request"
- Décrire les changements
- Soumettre

## 📝 Format des Commits

Utilisez le format conventionnel :
```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types de Commits
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Modification documentation
- `style`: Formatage, style
- `refactor`: Refonte du code
- `test`: Ajout/modification tests
- `chore`: Maintenance

### Exemples
```
feat(seances): ajouter export PDF du planning

fix(forms): corriger validation date

docs(readme): ajouter guide déploiement

style: appliquer PEP 8
```

## 🧪 Testing

Avant de soumettre une PR :

```bash
# Vérifier la configuration
python test.py

# Lancer l'application
python run.py

# Tester les fonctionnalités modifiées
```

## 📐 Guidelines de Code

### Python (PEP 8)
```python
# Noms clairs
def calculate_end_time(start_time, duration):
    pass

# Docstrings
def my_function():
    """Description courte.
    
    Description plus longue si nécessaire.
    """
    pass

# Type hints (optionnel mais bienvenu)
def format_time(hours: int, minutes: int = 0) -> str:
    return f"{hours:02d}:{minutes:02d}"
```

### HTML/Jinja2
```html
<!-- Indentation 2 espaces -->
<div class="card">
  <div class="card-body">
    <h5 class="card-title">{{ title }}</h5>
  </div>
</div>
```

### CSS
```css
/* Utiliser les variables CSS */
.my-element {
    color: var(--primary);
    transition: all var(--transition-base);
}
```

### JavaScript (ES6)
```javascript
// Arrow functions
const addRipple = (event) => {
    // code
};

// Const par défaut
const myVar = 'value';

// Template literals
console.log(`Variable: ${myVar}`);
```

## 🐛 Signaler des Bugs

Ouvrez une issue avec:
1. **Titre descriptif** - Ex: "Planning ne s'affiche pas sur mobile"
2. **Description** - Quoi et comment reproduire
3. **Environnement** - Python version, OS, navigateur
4. **Screenshots** - Si applicable
5. **Logs** - Erreurs dans la console

## 💡 Proposer des Fonctionnalités

Ouvrez une issue avec:
1. **Titre clair** - Ex: "Ajouter export Excel"
2. **Description** - Cas d'usage et bénéfices
3. **Exemple** - Comment l'utiliser
4. **Alternatives** - Autres solutions envisagées

## 📚 Documentation

- Mettre à jour [README_PUBLIC.md](README_PUBLIC.md) pour les changements publics
- Ajouter des commentaires au code complexe
- Créer des docs pour les nouvelles routes API
- Tenir à jour le [MODELE_DONNEES.md](MODELE_DONNEES.md)

## 🔄 Processus de Révision

1. **Vérifications Automatiques** - Tests doivent passer
2. **Révision Code** - Au moins 1 mainteneur
3. **Feedback** - Répondre aux questions/demandes
4. **Approbation** - Puis fusion dans main

## 🎓 Ressources

- **Flask Docs**: https://flask.palletsprojects.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/
- **Bootstrap 5**: https://getbootstrap.com/
- **PEP 8**: https://www.python.org/dev/peps/pep-0008/

## 🚀 Idées de Contributions

- [ ] Ajouter tests unitaires
- [ ] Améliorer UI (dark mode, animations)
- [ ] Ajouter authentification
- [ ] Créer API REST complète
- [ ] Documenter déploiement Docker
- [ ] Ajouter notifications email
- [ ] Optimiser requêtes BD
- [ ] Traduire en anglais

## ⚖️ License

En contribuant, vous acceptez que vos contributions soient sous license MIT.

---

## 🙏 Merci !

Votre contribution rend ce projet meilleur. Nous apprécions votre aide !

Pour toute question, ouvrez une issue ou contactez les mainteneurs.

**Happy Coding! 🚀**
