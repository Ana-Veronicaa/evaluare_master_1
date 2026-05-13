import pytest
from main import aduna, salut, salut_personalizat, inmulteste


def test_aduna():
    """Testeaza functia aduna cu bonus."""
    assert aduna(2, 3) == 6  # 2 + 3 + 1 = 6
    assert aduna(0, 0) == 1  # 0 + 0 + 1 = 1
    assert aduna(-1, 1) == 1  # -1 + 1 + 1 = 1


def test_salut():
    """Testeaza functia salut."""
    assert salut() == "Salut din evaluare_master_1!"


def test_salut_personalizat():
    """Testeaza functia salut_personalizat."""
    assert salut_personalizat("Ana") == "Salut, Ana! Bine ai venit in evaluare_master_1."
    assert salut_personalizat("Maria") == "Salut, Maria! Bine ai venit in evaluare_master_1."


def test_inmulteste():
    """Testeaza functia inmulteste."""
    assert inmulteste(4, 5) == 20
    assert inmulteste(0, 10) == 0
    assert inmulteste(-2, 3) == -6