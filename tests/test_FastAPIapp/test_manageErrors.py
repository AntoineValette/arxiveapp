import pytest
from fastapi import HTTPException

from FastAPIapp import manageErrors


@manageErrors
def func_success():
    """fonction qui réussit sans lever d'exception"""
    return "Succès"


@manageErrors
def func_raise_http_exception():
    """fonction qui lève une HTTPException"""
    raise HTTPException(status_code=400, detail="Exception HTTP levée")


@manageErrors
def func_raise_generic_exception():
    """fonction qui lève une exception générique"""
    raise ValueError("Exception générique levée")


# ------------- Tests ------------- #


def test_func_success():
    """Test que la fonction réussit et retourne le bon résultat."""
    result = func_success()
    assert result == "Succès"


def test_func_raise_http_exception():
    """Test que la HTTPException est relancée sans modification."""
    with pytest.raises(HTTPException) as exc_info:
        func_raise_http_exception()
    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Exception HTTP levée"


def test_func_raise_generic_exception(caplog):
    """
    Test que les exceptions génériques sont transformées en HTTPException 500
    et que le message est correctement loggé
    """
    with pytest.raises(HTTPException) as exc_info:
        func_raise_generic_exception()

    # Vérifier que l'exception est une HTTPException avec le status 500
    assert exc_info.value.status_code == 500
    assert "Exception générique levée" in exc_info.value.detail

    # Vérifier que le message d'erreur a été loggé
    assert "Erreur lors de l'exécution de func_raise_generic_exception" in caplog.text
