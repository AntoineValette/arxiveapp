import argparse

import pytest

from LoadData import nb_in_range


def test_nb_in_range_valid():
    """teste scénario où nb valide"""
    assert nb_in_range("1") == 1
    assert nb_in_range("199") == 199
    assert nb_in_range("100") == 100


def test_nb_in_range_non_int():
    """teste scénario où nb n'est pas entier"""
    with pytest.raises(argparse.ArgumentTypeError) as excinfo:
        nb_in_range("abc")
    assert "'abc' n'est pas un entier valide." in str(excinfo.value)


def test_nb_in_range_too_low():
    """teste scénario où nb est trop petit"""
    with pytest.raises(argparse.ArgumentTypeError) as excinfo:
        nb_in_range("0")
    assert "Le nombre doit être entre 1 et 199" in str(excinfo.value)


def test_nb_in_range_too_high():
    """teste scénario où nb est trop grand"""
    with pytest.raises(argparse.ArgumentTypeError) as excinfo:
        nb_in_range("200")
    assert "Le nombre doit être entre 1 et 199" in str(excinfo.value)
