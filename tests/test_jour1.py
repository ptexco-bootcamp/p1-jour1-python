"""Tests du Jour 1. Ne pas modifier : le formateur verifie que ce fichier est intact.

Ils verifient les 4 livrables produits par le notebook TP_jour1.ipynb.
Un test rouge indique l'etape du notebook a revoir.
"""
from pathlib import Path

import pandas as pd
import pytest

RACINE = Path(__file__).resolve().parents[1]
INVENTAIRE = RACINE / "resultats" / "inventaire_LFJ-3.csv"
RACCORDE = RACINE / "resultats" / "LFJ-3_raccorde.csv"
MOYENNES = RACINE / "resultats" / "moyennes_par_zone.csv"
FIGURE = RACINE / "figures" / "log_composite_LFJ-3.png"


def lire(chemin, etape):
    assert chemin.exists(), (
        f"{chemin.relative_to(RACINE)} introuvable : executez l'etape {etape} du notebook, "
        "puis git add -A, commit, push."
    )
    return pd.read_csv(chemin, index_col=0)


# ===================================================== Livrable 1 : inventaire (etape 3.2)
@pytest.fixture(scope="module")
def inv():
    return lire(INVENTAIRE, "3.2")


def test_inventaire_colonnes(inv):
    for col in ["UNITE", "DEBUT", "FIN", "PCT_PRESENT"]:
        assert col in inv.columns, f"colonne {col} absente de l'inventaire (etape 3.2)"
    for c in ["GR", "RHOB", "NPHI", "RD"]:
        assert c in inv.index, f"la courbe {c} doit avoir sa ligne dans l'inventaire"


def test_inventaire_intervalles(inv):
    assert inv.loc["GR", "DEBUT"] == pytest.approx(1939.0), (
        "GR commence a 1939 ft : le fichier commence plus haut, mais sans mesures (etape 2.3)"
    )
    assert inv.loc["GR", "FIN"] == pytest.approx(3320.75), (
        "GR s'arrete a 3320,75 ft : en dessous, ce sont des -9999 (etapes 1.3 et 2.3)"
    )


def test_inventaire_pourcentages(inv):
    assert ((inv["PCT_PRESENT"] >= 0) & (inv["PCT_PRESENT"] <= 100)).all(), "PCT_PRESENT est un pourcentage, entre 0 et 100"
    assert inv.loc["GR", "PCT_PRESENT"] == pytest.approx(42.3, abs=0.2), (
        "pourcentage de mesures de GR sur le log raccorde : notna().mean() * 100 (etapes 2.2 et 3.2)"
    )


# ===================================================== Livrable 2 : log raccorde (etapes 3.1 et 4.1)
@pytest.fixture(scope="module")
def log():
    return lire(RACCORDE, "4.1")


def test_raccord(log):
    assert log.index.min() == pytest.approx(294.25) and log.index.max() == pytest.approx(3559.75), (
        "le log raccorde va du haut du run 1 (294,25 ft) au bas du run 2 (3559,75 ft) (etape 3.1)"
    )
    assert log.index.is_unique, "une profondeur apparait deux fois : enlevez le doublon a 2270 ft (etape 3.1)"
    assert log.index.is_monotonic_increasing, "triez par profondeur : sort_index() (etape 3.1)"
    assert len(log) == 13063


def test_raccord_sans_9999(log):
    assert not (log.select_dtypes("number") == -9999).any().any(), (
        "il reste des -9999 : ils doivent devenir NaN (na_values, etape 1.3)"
    )


def test_zones(log):
    assert "ZONE" in log.columns, "colonne ZONE absente (etape 4.1)"
    assert log.loc[3200.0, "ZONE"] == "Solid Mississippian"
    assert log.loc[2300.0, "ZONE"] == "Upper Stalnaker"
    assert pd.isna(log.loc[1950.0, "ZONE"]), "au-dessus du premier top (2006 ft), il n'y a pas de formation"
    assert pd.isna(log.loc[3540.0, "ZONE"]), "sous la base (3519 ft, nom absent), il n'y a pas de formation"


# ===================================================== Livrable 3 : moyennes (etape 4.2)
@pytest.fixture(scope="module")
def moy():
    return lire(MOYENNES, "4.2")


def test_moyennes(moy):
    for c in ["GR", "RHOB", "NPHI", "RD"]:
        assert c in moy.columns, f"colonne {c} absente des moyennes (etape 4.2)"
    assert len(moy) == 6, "une ligne par formation nommee : 6 formations"
    assert moy.index[0] == "Iatan", "gardez l'ordre des profondeurs : groupby(..., sort=False)"
    assert moy.loc["Solid Mississippian", "GR"] == pytest.approx(37, abs=1.5)
    assert moy.loc["Solid Mississippian", "RHOB"] == pytest.approx(2.59, abs=0.02)


# ===================================================== Livrable 4 : figure (etape 5)
def test_figure():
    assert FIGURE.exists(), "figures/log_composite_LFJ-3.png introuvable : executez l'etape 5, puis git add -A, commit, push."
    assert FIGURE.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", "la figure doit etre enregistree en PNG"
    assert FIGURE.stat().st_size > 20_000, "la figure est presque vide : verifiez les trois pistes (etape 5)"
