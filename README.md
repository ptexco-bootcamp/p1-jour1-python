# Jour 1 — Lire et inventorier les diagraphies

**PTExCO Digital Geosciences Bootcamp — Phase 1 : Geoscience Data Analytics with Python**

> Question du jour : **« Qu'y a-t-il dans ce fichier ? »**
> Puits LFJ-3, champ South-Maddix (Central Maddix, Kansas) : run 1 (LAS), run 2 (CSV) et tops. Profondeurs en pieds.

## Vos 4 livrables

| Fichier | Produit à l'étape du notebook |
| --- | --- |
| `resultats/inventaire_LFJ-3.csv` | 3.2 |
| `resultats/LFJ-3_raccorde.csv` | 4.1 |
| `resultats/moyennes_par_zone.csv` | 4.2 |
| `figures/log_composite_LFJ-3.png` | 5 |

`pytest -q` vérifie les données et les 4 livrables : 11 tests en vert à la fin de la journée.

## Comment travailler

1. Ouvrez le dossier dans VS Code et choisissez l'interpréteur `ptexco-geo`.
2. Ouvrez `TP_jour1.ipynb` et exécutez les cellules dans l'ordre. Dans les cellules à compléter, remplacez chaque `...`.
3. Après chaque partie, dans le terminal : `pytest -q`. Le message d'un test rouge indique l'étape à revoir.
4. En fin de journée : enregistrez le notebook, puis `git add -A`, `git commit -m "Jour 1"`, `git push`, coche verte sur GitHub.

| Partie | Ce que vous utilisez |
| --- | --- |
| 1. Lire | lasio (`lasio.read`), pandas (`read_csv`, `skiprows`, `na_values`, `set_index`) |
| 2. Inventorier | pandas (`notna`, `mean`, `dropna`, `describe`) |
| 3. Raccorder | pandas (`concat`, `index.duplicated`, `to_csv`) |
| 4. Zones | pandas (`merge_asof`, `groupby`) |
| 5. Graphique | matplotlib |

Ne modifiez pas le dossier `tests/` : le formateur vérifie qu'il est intact.

## Données

Les données ne sont **pas** dans ce modèle public : vous les avez reçues par e-mail (PTExCO_Donnees_Phase1.zip). Copiez tout le contenu du dossier `jour1` dans `data/` de votre copie privée avant de commencer. Détails : `data/LISEZMOI.md`.

Votre dépôt doit rester privé. Voir `DATA_LICENSE.md`.
