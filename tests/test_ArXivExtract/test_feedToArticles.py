import pytest
from fastapi import HTTPException

from Article import Article
from ArXivExtract import feedToArticles
from tests.conftest import valid_feed


def test_feedToArticles():
    """
    teste le scénario normal
    """
    feedTest = valid_feed()

    articlesTest = feedToArticles(feedTest)
    assert isinstance(articlesTest, list)
    assert len(articlesTest) == 1

    articleTest0 = articlesTest[0]
    assert isinstance(articleTest0, Article)


def test_feedToArticles_Empty():
    """
    teste le scénario anormal où la feed serait vide
    """
    feed = []
    articles = feedToArticles(feed)
    assert isinstance(articles, list)
    assert len(articles) == 0


def test_feedToArticles_Exception():
    """
    Teste le scénario où il y aurait une exception car feed invalide
    """
    # feed invalide
    invalid_feed = ["test", 404, {"bug": "je suis un bug"}]

    # Vérifier qu'une HTTPException est levée
    with pytest.raises(HTTPException) as exc_info:
        feedToArticles(invalid_feed)

    # Assertions
    assert exc_info.value.status_code == 404
    assert "la feed n'est pas convertible en liste d'articles" in exc_info.value.detail
