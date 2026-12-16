"""PTExCO - Phase 1, Jour 1 : lire et inventorier les diagraphies (LFJ-3, Central Maddix).

Completez chaque fonction a la place de `raise NotImplementedError`.
Verifiez avec : pytest -q   (ou une seule fonction : pytest -q -k couverture)
"""
import lasio
import matplotlib.pyplot as plt
import pandas as pd


# ===================================================== 1. Lire
def lire_las(chemin):
    """Fichier LAS -> DataFrame indexe par la profondeur.

    L'index doit s'appeler 'DEPTH'. lasio remplace deja la valeur NULL (-9999) par NaN.
    Indices : lasio.read(chemin).df(), puis df.index.name = "DEPTH"
    """
    raise NotImplementedError("A completer")


def lire_csv_puits(chemin, col_profondeur="MD"):
    """CSV de diagraphies -> DataFrame numerique indexe par la profondeur (index nomme 'DEPTH').

    Le CSV a une 2e ligne d'unites (ft, GAPI...) et code les valeurs manquantes -9999.
    Ne gardez que les colonnes numeriques (pas wellName ni datasetName).
    Indices : pd.read_csv(chemin, skiprows=[1], na_values=[-9999]),
              .set_index(col_profondeur), .select_dtypes("number")
    """
    raise NotImplementedError("A completer")


def lire_tops(chemin):
    """CSV de tops -> DataFrame a deux colonnes : TOP (profondeur) et ZONE (nom), trie par profondeur.

    Meme format que le CSV de logs (ligne d'unites, -9999). Renommez MD -> TOP et "Zone Name" -> ZONE.
    Indices : pd.read_csv(..., na_values=[-9999, "-9999"]), .rename(columns={...})[["TOP", "ZONE"]]
    """
    raise NotImplementedError("A completer")


# ===================================================== 2. Inventorier
def taux_remplissage(df):
    """Pourcentage de valeurs presentes (non NaN) dans chaque colonne, entre 0 et 100.

    Renvoie une Series : une valeur par colonne. Indice : df.notna().mean()
    """
    raise NotImplementedError("A completer")


def couverture(df):
    """Pour chaque courbe : premiere et derniere profondeur ou elle a une valeur.

    Renvoie un DataFrame : une ligne par courbe, colonnes DEBUT et FIN.
    Indices : s.first_valid_index(), s.last_valid_index(), df.apply(...)
    """
    raise NotImplementedError("A completer")


def intervalle(df, toit, base):
    """Lignes dont la profondeur (l'index) est comprise entre toit et base, inclus.

    Indice : df.loc[toit:base]
    """
    raise NotImplementedError("A completer")


def filtrer(df, courbe, mini=None, maxi=None):
    """Lignes ou la courbe est >= mini et <= maxi. Une borne None est ignoree.

    Les lignes ou la courbe vaut NaN sont exclues.
    Exemple : filtrer(df, "GR", maxi=40) -> les lignes ou GR <= 40
    Indices : un masque booleen, df[courbe] >= mini, combine avec &
    """
    raise NotImplementedError("A completer")


# ===================================================== 3. Raccorder les runs
def raccorder(haut, bas):
    """Run du haut + run du bas -> un seul log : courbes communes, une seule ligne par profondeur.

    Au recouvrement (meme profondeur dans les deux runs), gardez la valeur du run du haut.
    Le resultat est trie par profondeur, index nomme 'DEPTH'.
    Indices : pd.concat([...]), tout.index.duplicated(keep="first"), .sort_index()
    """
    raise NotImplementedError("A completer")


# ===================================================== 4. Zones et statistiques
def ajouter_zone(df, tops):
    """Copie du DataFrame avec une colonne ZONE : le nom du dernier top au-dessus de chaque profondeur.

    Au-dessus du premier top, ZONE vaut NaN. Le DataFrame d'origine ne doit pas etre modifie.
    Indices : pd.merge_asof(df.reset_index(), tops, left_on="DEPTH", right_on="TOP"),
              puis .drop(columns="TOP").set_index("DEPTH")
    """
    raise NotImplementedError("A completer")


def moyennes_par_zone(df, courbes):
    """Moyenne de chaque courbe par ZONE, dans l'ordre des profondeurs : une ligne par zone.

    Indice : df.groupby("ZONE", sort=False)[courbes].mean()
    """
    raise NotImplementedError("A completer")


# ===================================================== 5. Graphique
def log_composite(df, titre="", tops=None):
    """Log composite a 3 pistes : GR | RHOB | NPHI, profondeur croissante vers le bas.

    Renvoie la figure matplotlib. Conventions : GR 0-150 gAPI (vert),
    RHOB 1.95-2.95 g/cc (rouge), NPHI 0.45 a -0.15 v/v (bleu, echelle inversee).
    Si tops est donne : une ligne horizontale par top compris dans l'intervalle trace, sur chaque piste.
    Indices : fig, axes = plt.subplots(1, 3, figsize=(8, 10), sharey=True),
              ax.plot(df[courbe], df.index), ax.axhline(profondeur), axes[0].invert_yaxis()
    """
    raise NotImplementedError("A completer")
