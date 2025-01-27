import pytest
from fastapi import HTTPException

from ArXivExtract import feedToArticles, printFeed
from tests.conftest import valid_feed


def test_printFeed(capfd):
    """
    teste le scénario normal : impression d'une feed valide
    """

    feedTest = valid_feed()

    articles = feedToArticles(feedTest)

    s = ""
    for article in articles:
        s = s + str(article) + "\n"

    printFeed(feedTest)

    # capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == s


def test_printFeed_empty(capfd):
    """
    teste le scénario où la feed est un array vide
    """
    feed = []
    printFeed(feed)

    # Capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == ""


def test_prinTFeed_exception(capsys):
    """
    teste le scénario où il y aurait une exception car feed invalide
    """
    invalid_feed = ["test", 404, {"bug": "je suis un bug"}]

    # check qu'une HTTPException est levée
    with pytest.raises(HTTPException) as exc_info:
        printFeed(invalid_feed)

    # assertions
    assert exc_info.value.status_code == 404
    assert "la feed n'est pas au bon format." in exc_info.value.detail
    assert "Erreur :" in exc_info.value.detail

    # Capture the output printed to stdout.
    out, err = capsys.readouterr()
    assert out == ""
