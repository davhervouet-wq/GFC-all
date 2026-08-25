# Planning mensuel — Google Sheets à dates automatiques

Classeur : **« Planning Septembre 2026 — nouvelle DA »** (Google Sheets, onglets
« Septembre 2026 » et « Octobre 2026 »).

## Fonctionnement

Sur chaque onglet mensuel, **une seule cellule se modifie : A3**, la date de la
première « Semaine du » (le lundi de la semaine qui contient le 1er du mois —
saisir le 1er du mois fonctionne aussi). Tout le reste est recalculé par formules :

- **le mois et l'année du titre** (« PLANNING — OCTOBRE 2026 »), dérivés de la fin
  de la 1re semaine, qui contient toujours le 1er du mois ;
- **les dates de début et de fin des 5 semaines**, recalées sur les lundis ;
- **les dates du second tableau** (miroir du premier) ;
- **les totaux mensuels** (`TOTAL MOIS = SOMME` des totaux hebdo).

Pour créer un nouveau mois : dupliquer l'onglet du mois précédent, changer A3,
puis saisir les horaires.

Une mise en forme conditionnelle colore automatiquement les cases selon leur
contenu : RH, CP, Férié, Récup, ECOLE, « Mois précédent / Mois suivant ».

## Régénérer le classeur

`generate_planning.py` reconstruit le fichier xlsx complet (structure, formules,
mise en forme). Il a servi à créer le Google Sheet (import xlsx converti par
Drive) et permet de le régénérer ou de l'adapter :

```bash
pip install openpyxl
python3 planning/generate_planning.py   # produit planning_nouvelle_DA.xlsx
```

Le fichier produit s'importe dans Google Drive avec conversion en Google Sheets.
