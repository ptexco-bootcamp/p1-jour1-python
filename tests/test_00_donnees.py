"""Verifie que les donnees recues par e-mail sont bien dans data/. Ne pas modifier."""
from pathlib import Path

import pytest

DATA = Path(__file__).resolve().parents[1] / "data"
ATTENDUS = [
    "LFJ-3_Run1.las",
    "LFJ-3_Run2.csv",
    "LFJ-3_Tops.csv",
]


@pytest.mark.parametrize("nom", ATTENDUS)
def test_donnees_presentes(nom):
    assert (DATA / nom).exists(), (
        f"data/{nom} manquant : copiez dans data/ les fichiers du dossier jour1 recus par e-mail, "
        "puis Commit et Push. Les autres tests echouent tant que les donnees manquent."
    )
