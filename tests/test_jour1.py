"""Tests du Jour 1. Ne pas modifier : le formateur verifie que ce fichier est intact."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

import exercices as ex

DATA = Path(__file__).resolve().parents[1] / "data"


@pytest.fixture(scope="module")
def run1():
    return ex.lire_las(DATA / "LFJ-3_Run1.las")


@pytest.fixture(scope="module")
def run2():
    return ex.lire_csv_puits(DATA / "LFJ-3_Run2.csv")


@pytest.fixture(scope="module")
def tops():
    return ex.lire_tops(DATA / "LFJ-3_Tops.csv")


@pytest.fixture
def mini():
    return pd.DataFrame({"GR": [100.0, 80.0, np.nan, 35.0, 30.0],
                         "RHOB": [2.6, 2.6, 2.5, 2.3, 2.6]},
                        index=pd.Index([3100.0, 3100.25, 3100.5, 3100.75, 3101.0], name="DEPTH"))


@pytest.fixture
def mini_tops():
    return pd.DataFrame({"TOP": [3100.25, 3100.75], "ZONE": ["A", "B"]})


# ===================================================== 1. Lire
def test_lire_las(run1):
    assert isinstance(run1, pd.DataFrame)
    assert run1.index.name == "DEPTH"
    for c in ["GR", "RHOB", "NPHI", "RD"]:
        assert c in run1.columns
    assert (run1["GR"] == -9999).sum() == 0, "les valeurs -9999 doivent devenir NaN"
    assert run1.index.is_monotonic_increasing


def test_lire_csv_puits(run2):
    assert run2.index.name == "DEPTH"
    assert "MD" not in run2.columns
    assert "wellName" not in run2.columns, "ne gardez que les colonnes numeriques"
    assert run2["GR"].dtype.kind == "f", "la ligne d'unites ne doit pas etre lue comme une mesure"
    assert run2.index.min() == pytest.approx(2270.0)
    assert (run2["GR"] == -9999).sum() == 0, "les valeurs -9999 doivent devenir NaN"


def test_lire_tops(tops):
    assert list(tops.columns) == ["TOP", "ZONE"]
    assert len(tops) == 7
    assert tops["TOP"].iloc[0] == pytest.approx(2006.0)
    assert tops["TOP"].is_monotonic_increasing
    assert pd.isna(tops["ZONE"].iloc[-1]), "le dernier nom vaut -9999 : il doit devenir NaN"


# ===================================================== 2. Inventorier
def test_taux_remplissage(run1):
    t = ex.taux_remplissage(run1)
    assert isinstance(t, pd.Series)
    assert t["GR"] == pytest.approx(100 * run1["GR"].notna().mean())
    assert ((t >= 0) & (t <= 100)).all()


def test_couverture(run1, run2):
    c1 = ex.couverture(run1)
    assert list(c1.columns) == ["DEBUT", "FIN"]
    assert c1.loc["GR", "DEBUT"] == pytest.approx(1939.0), "le run 1 commence a 294 ft mais GR n'existe qu'a partir de 1939 ft"
    assert c1.loc["GR", "FIN"] == pytest.approx(2270.0)
    assert ex.couverture(run2).loc["GR", "FIN"] == pytest.approx(3320.75)


def test_intervalle(run2):
    zone = ex.intervalle(run2, 3150, 3300)
    assert zone.index.min() >= 3150 and zone.index.max() <= 3300
    assert len(zone) == 601, "pas de 0,25 ft : 601 echantillons de 3150 a 3300 ft inclus"


def test_filtrer(mini):
    assert list(ex.filtrer(mini, "GR", maxi=40).index) == [3100.75, 3101.0]
    assert list(ex.filtrer(mini, "GR", mini=35, maxi=90).index) == [3100.25, 3100.75]
    assert len(ex.filtrer(mini, "GR")) == 4, "les NaN sont exclus"


# ===================================================== 3. Raccorder les runs
def test_raccorder(run1, run2):
    tout = ex.raccorder(run1, run2)
    assert tout.index.name == "DEPTH"
    assert tout.index.is_unique, "une seule ligne par profondeur (2270 ft est dans les deux runs)"
    assert tout.index.is_monotonic_increasing
    assert len(tout) == len(run1) + len(run2) - 1
    assert tout.index.min() == pytest.approx(294.25) and tout.index.max() == pytest.approx(3559.75)
    assert tout.loc[2270.0, "GR"] == pytest.approx(run1.loc[2270.0, "GR"])


def test_raccorder_garde_le_haut(mini):
    bas = mini.copy() * 0
    tout = ex.raccorder(mini.iloc[:3], bas.iloc[2:])
    assert len(tout) == 5
    assert tout.loc[3100.5, "RHOB"] == pytest.approx(2.5), "au recouvrement, on garde le run du haut"


# ===================================================== 4. Zones et statistiques
def test_ajouter_zone(mini, mini_tops):
    out = ex.ajouter_zone(mini, mini_tops)
    assert "ZONE" not in mini.columns, "le DataFrame d'origine ne doit pas etre modifie"
    assert out.index.name == "DEPTH" and "TOP" not in out.columns
    assert pd.isna(out["ZONE"].iloc[0]), "au-dessus du premier top : NaN"
    assert list(out["ZONE"].iloc[1:]) == ["A", "A", "B", "B"]


def test_ajouter_zone_lfj3(run1, run2, tops):
    z = ex.ajouter_zone(ex.raccorder(run1, run2), tops)
    assert z.loc[3200.0, "ZONE"] == "Solid Mississippian"
    assert z.loc[2300.0, "ZONE"] == "Upper Stalnaker"
    assert pd.isna(z.loc[1950.0, "ZONE"])


def test_moyennes_par_zone(mini, mini_tops):
    m = ex.moyennes_par_zone(ex.ajouter_zone(mini, mini_tops), ["GR", "RHOB"])
    assert list(m.index) == ["A", "B"], "une ligne par zone, dans l'ordre des profondeurs"
    assert m.loc["A", "GR"] == pytest.approx(80.0)
    assert m.loc["B", "RHOB"] == pytest.approx(2.45)


# ===================================================== 5. Graphique
def test_log_composite(run2, tops):
    zone = ex.intervalle(run2, 2900, 3300)
    fig = ex.log_composite(zone, titre="LFJ-3")
    axes = fig.get_axes()
    assert len(axes) == 3, "trois pistes : GR, RHOB, NPHI"
    haut, bas = axes[0].get_ylim()
    assert haut > bas, "la profondeur doit augmenter vers le bas (axe inverse)"
    labels = " ".join(ax.get_xlabel() for ax in axes)
    for c in ["GR", "RHOB", "NPHI"]:
        assert c in labels
    n_sans = len(axes[1].get_lines())
    fig2 = ex.log_composite(zone, titre="LFJ-3", tops=tops)
    assert len(fig2.get_axes()[1].get_lines()) == n_sans + 1, "un seul top (3127 ft) entre 2900 et 3300 ft"
