import  pytest
from fastapi import HTTPException
from ArXivExtract import getFeed
from time import struct_time
import requests
from unittest.mock import patch

def test_getFeed():
    """"
    Teste le scénario où tout se passe bien
    vérifie que l'api ARXIV fonctionne
    """
    nb=6
    feed=getFeed(nb)

    assert isinstance(feed, list)
    assert len(feed) == nb

    for article in feed:
        assert isinstance(article.id, str)
        assert article.id[:17]=="http://arxiv.org/"
        assert isinstance(article.title, str)
        assert isinstance(article.published_parsed,struct_time )
        assert isinstance(article.updated_parsed, struct_time)
        assert isinstance(article.authors, list)
        assert isinstance(article.tags, list)
        assert isinstance(article.summary, str)


def test_getFeed_valeurs_extremes():
    """
    scénario où nb<1 et nb>199
    """
    feed=getFeed(0)
    assert isinstance(feed, list)
    assert len(feed) == 1

    feed = getFeed(200)
    assert isinstance(feed, list)
    assert len(feed) == 1

    feed = getFeed(50000000)
    assert isinstance(feed, list)
    assert len(feed) == 1


@patch("ArXivExtract.requests.get")
@patch("ArXivExtract.feedparser.parse")
def test_getFeed_exception(mock_parse, mock_get, capsys):
    """
    Teste le scénario où requests.get lève une exception de connexion
    """
    # Configurer le mock pour lever une ConnectionError
    mock_get.side_effect = requests.exceptions.ConnectionError("Failed to connect")

    nb = 10

    # Vérifier qu'une HTTPException est levée
    with pytest.raises(HTTPException) as exc_info:
        feed = getFeed(nb)

    # Assertions sur l'exception levée
    assert exc_info.value.status_code == 500
    assert "Erreur inattendue avec GetFeed" in exc_info.value.detail

    # Vérifier que requests.get a été appelé avec l'URL correcte
    expected_url = (
        'http://export.arxiv.org/api/query?'
        'search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG&'
        f'start=0&max_results={nb}&sortBy=submittedDate&sortOrder=descending'
    )
    mock_get.assert_called_once_with(expected_url, timeout=60)

    # Vérifier que feedparser.parse n'a pas été appelé
    mock_parse.assert_not_called()

    # Vérifier que l'erreur a été imprimée (si applicable)
    captured = capsys.readouterr().out
    #assert "Erreur avec URL de l'api ArXiv" in captured











