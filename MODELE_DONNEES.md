# Modèle Conceptuel de Données

## Diagramme Entité-Association (MCD)

```
┌─────────────────────────────────────────────────────────────────────┐
│                          FORMATION                                   │
├─────────────────────────────────────────────────────────────────────┤
│ PK  id              : INTEGER                                        │
│     nom             : VARCHAR(200) [UNIQUE]                          │
│     nb_groupes_td   : INTEGER (défaut: 1)                           │
│     nb_groupes_tp   : INTEGER (défaut: 1)                           │
│     date_creation   : DATETIME                                       │
└─────────────────────────────────────────────────────────────────────┘
         ▲ 1                                    1 ▼       1 ▼       1 ▼
         │                                      │         │         │
    "possède"                            "contient"  "a des"   "planifie"
         │                                      │         │         │
         │ N                                  N │       N │       N │
┌────────┴──────────┐              ┌──────────┴──┐  ┌──────┴──────┐  │
│     MODULE        │              │  ENSEIGNANT │  │   SEANCE    │  │
├───────────────────┤              ├─────────────┤  ├─────────────┤  │
│ PK  id            │              │ PK  id      │  │ PK  id      │◄─┘
│ FK  formation_id  │              │ FK  formation_id│ FK  formation_id
│     code          │              │     nom     │  │ FK  module_id
│     libelle       │              │     prenom  │  │ FK  enseignant_id
│     heures_cm     │              └─────────────┘  │     type_seance
│     heures_td     │                    ▲          │     date
│     heures_tp     │                    │          │     heure_debut
└───────┬───────────┘            "enseigne"│        │     duree
        │                                   │        │     groupe_td
        │ 1                                 │        │     groupe_tp
        │                              "affecté" │  │     description
        │                            à          N │  └─────────────┘
        │                                   │        │
        │ N                                 │        │
        │                              ┌────┴───────┘
        │                              │
        └──────────────────────────────┤
                                       N
                              ┌────────┴────────┐
                              │  AFFECTATION    │
                              ├─────────────────┤
                              │ PK  id          │
                              │ FK  module_id   │
                              │ FK  enseignant_id
                              │     heures_cm   │
                              │     heures_td   │
                              │     heures_tp   │
                              └─────────────────┘
```

## Définition des Entités

### FORMATION
Représente une formation/promotion (ex: BUT Informatique 1ère année)

| Attribut | Type | Contrainte | Description |
|----------|------|-----------|-------------|
| id | INTEGER | PK | Identifiant unique |
| nom | VARCHAR(200) | UNIQUE, NOT NULL | Nom de la formation |
| nb_groupes_td | INTEGER | NOT NULL, DEFAULT 1 | Nombre de groupes TD |
| nb_groupes_tp | INTEGER | NOT NULL, DEFAULT 1 | Nombre de groupes TP |
| date_creation | DATETIME | DEFAULT NOW() | Date de création |

### MODULE
Représente une unité d'enseignement (UE) ou module

| Attribut | Type | Contrainte | Description |
|----------|------|-----------|-------------|
| id | INTEGER | PK | Identifiant unique |
| formation_id | INTEGER | FK → FORMATION | Référence la formation |
| code | VARCHAR(50) | NOT NULL | Code du module (ex: ALG101) |
| libelle | VARCHAR(200) | NOT NULL | Libellé du module |
| heures_cm | FLOAT | NOT NULL, ≥ 0 | Heures de CM prévues |
| heures_td | FLOAT | NOT NULL, ≥ 0 | Heures de TD prévues |
| heures_tp | FLOAT | NOT NULL, ≥ 0 | Heures de TP prévues |
| | | UNIQUE(formation_id, code) | Un code unique par formation |

### ENSEIGNANT
Représente un intervenant/professeur

| Attribut | Type | Contrainte | Description |
|----------|------|-----------|-------------|
| id | INTEGER | PK | Identifiant unique |
| formation_id | INTEGER | FK → FORMATION | Référence la formation |
| nom | VARCHAR(100) | NOT NULL | Nom de famille |
| prenom | VARCHAR(100) | NOT NULL | Prénom |

### AFFECTATION
Représente l'affectation d'heures d'un enseignant à un module

| Attribut | Type | Contrainte | Description |
|----------|------|-----------|-------------|
| id | INTEGER | PK | Identifiant unique |
| module_id | INTEGER | FK → MODULE | Référence le module |
| enseignant_id | INTEGER | FK → ENSEIGNANT | Référence l'enseignant |
| heures_cm | FLOAT | NOT NULL, ≥ 0 | Heures CM affectées |
| heures_td | FLOAT | NOT NULL, ≥ 0 | Heures TD affectées |
| heures_tp | FLOAT | NOT NULL, ≥ 0 | Heures TP affectées |
| | | UNIQUE(module_id, enseignant_id) | Un enseignant par module |

### SEANCE
Représente une séance planifiée

| Attribut | Type | Contrainte | Description |
|----------|------|-----------|-------------|
| id | INTEGER | PK | Identifiant unique |
| formation_id | INTEGER | FK → FORMATION | Référence la formation |
| module_id | INTEGER | FK → MODULE | Référence le module |
| enseignant_id | INTEGER | FK → ENSEIGNANT | Référence l'enseignant |
| type_seance | VARCHAR(2) | NOT NULL | CM, TD ou TP |
| date | DATE | NOT NULL | Date de la séance |
| heure_debut | TIME | NOT NULL | Heure de début |
| duree | FLOAT | NOT NULL, > 0 | Durée en heures |
| groupe_td | INTEGER | NULLABLE | Numéro du groupe TD (si TD) |
| groupe_tp | INTEGER | NULLABLE | Numéro du groupe TP (si TP) |
| description | VARCHAR(500) | NULLABLE | Description libre |
| date_creation | DATETIME | DEFAULT NOW() | Date de création |

## Règles de Gestion

### RG1 : Unicité
- Un code de module est unique par formation
- Un enseignant ne peut être affecté qu'une fois par module

### RG2 : Volumes Horaires
- La somme des heures affectées doit égaler les heures prévues (contrôle via UI)
- Les heures placées sont la somme des durées des séances

### RG3 : Groupes
- CM : groupe unique (pas de groupe_td ni groupe_tp)
- TD : groupes numérotés de 1 à nb_groupes_td
- TP : groupes numérotés de 1 à nb_groupes_tp

### RG4 : Contrôle des Quotas
- Une alerte est affichée si les heures placées dépassent les heures prévues

### RG5 : Suppression en Cascade
- Supprimer une formation supprime tous ses modules, enseignants et séances
- Supprimer un module supprime ses affectations et séances

## Intégrité Référentielle

```
FORMATION
    ├── CASCADE DELETE → MODULE
    ├── CASCADE DELETE → ENSEIGNANT
    └── CASCADE DELETE → SEANCE

MODULE
    ├── CASCADE DELETE → AFFECTATION
    └── CASCADE DELETE → SEANCE

ENSEIGNANT
    ├── CASCADE DELETE → AFFECTATION
    └── CASCADE DELETE → SEANCE

AFFECTATION
    └── RESTRICT DELETE (liaisons pour valider intégrité)
```

## Accès aux Données Clés

### Pour afficher les heures d'un module:
```
Total_heures = heures_cm + heures_td + heures_tp
Heures_placees_cm = SUM(duree) WHERE type_seance='CM'
Heures_placees_td = SUM(duree) WHERE type_seance='TD'
Heures_placees_tp = SUM(duree) WHERE type_seance='TP'
```

### Pour valider une affectation:
```
SUM(heures_cm) by module = module.heures_cm ✓
SUM(heures_td) by module = module.heures_td ✓
SUM(heures_tp) by module = module.heures_tp ✓
```

### Pour vérifier un quota:
```
IF (nouvelle_seance.duree + heures_placees) > heures_prevues
  THEN afficher ALERTE
```

---

*Modèle généré pour le projet "Gestion d'Emploi du Temps" - BUT Informatique*
