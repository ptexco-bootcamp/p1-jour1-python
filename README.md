# Jour 1 — Lire et inventorier les diagraphies

**PTExCO Digital Geosciences Bootcamp — Phase 1 : Geoscience Data Analytics with Python**

> Question du jour : **« Qu'y a-t-il dans ce fichier ? »**
> Puits LFJ-3, champ South-Maddix (Central Maddix, Kansas) : run 1 (LAS), run 2 (CSV) et tops. Profondeurs en pieds.

## Votre livrable

1. Les 16 tests de `pytest -q` en vert (fonctions de `exercices.py` et présence des données).
2. L'inventaire du puits dans `resultats/inventaire_LFJ-3.csv`.
3. Les moyennes par formation dans `resultats/moyennes_par_zone.csv`.
4. Le log composite avec les tops dans `figures/log_composite_LFJ-3.png`.

## Comment travailler

1. Ouvrez le dossier dans VS Code et choisissez l'interpréteur `ptexco-geo`.
2. Ouvrez `TP_jour1.ipynb` et suivez-le dans l'ordre.
3. Chaque fois qu'il vous demande une fonction, complétez-la dans `exercices.py`.
4. Vérifiez dans le terminal : `conda activate ptexco-geo`, puis `pytest -q` (ou une seule fonction : `pytest -q -k couverture`).
5. En fin de journée : `git add -A`, `git commit -m "Jour 1"`, `git push`, coche verte sur GitHub.

| Partie | Fonctions à écrire | Bibliothèque |
| --- | --- | --- |
| 1. Lire | `lire_las`, `lire_csv_puits`, `lire_tops` | lasio, pandas (`read_csv`, `skiprows`, `na_values`) |
| 2. Inventorier | `taux_remplissage`, `couverture`, `intervalle`, `filtrer` | pandas (`notna`, `first_valid_index`, `.loc`, masques) |
| 3. Raccorder | `raccorder` | pandas (`concat`, `index.duplicated`) |
| 4. Zones | `ajouter_zone`, `moyennes_par_zone` | pandas (`merge_asof`, `groupby`) |
| 5. Graphique | `log_composite` | matplotlib |

Ne modifiez pas le dossier `tests/` : le formateur vérifie qu'il est intact.

## Données

Les données ne sont **pas** dans ce modèle public : vous les avez reçues par e-mail (PTExCO_Donnees_Phase1.zip). Copiez tout le contenu du dossier `jour1` dans `data/` de votre copie privée, puis Commit et Push, avant de commencer. Détails : `data/LISEZMOI.md`.

Votre dépôt doit rester privé. Voir `DATA_LICENSE.md`.
