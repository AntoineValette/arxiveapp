from ArXivExtract import getFeed
from time import struct_time
from unittest.mock import patch, MagicMock

def test_getFeed():
    '''
    Teste le scénario où tout se passe bien
    vérifie que l'api ARXIV fonctionne
    '''
    nb=10
    feed=getFeed(nb)

    assert get.call_count == nb

    assert isinstance(feed, list)
    assert len(feed) == nb

    article=feed[0]
    assert isinstance(article.id, str)
    assert article.id[:17]=="http://arxiv.org/"
    assert isinstance(article.title, str)
    assert isinstance(article.published_parsed,struct_time )
    assert isinstance(article.updated_parsed, struct_time)
    assert isinstance(article.authors, list)
    assert isinstance(article.arxiv_primary_category['term'], str)
    assert isinstance(article.tags, list)
    assert isinstance(article.summary, str)

def test_getFeed_Empty():
    nb=0
    feed=getFeed(nb)

    assert isinstance(feed, list)
    assert len(feed) == 1

    article=feed[0]
    assert isinstance(article.id, str)
    assert article.id[:17]=="http://arxiv.org/"
    assert isinstance(article.title, str)
    assert isinstance(article.published_parsed,struct_time )
    assert isinstance(article.updated_parsed, struct_time)
    assert isinstance(article.authors, list)
    assert isinstance(article.arxiv_primary_category['term'], str)
    assert isinstance(article.tags, list)
    assert isinstance(article.summary, str)

def test_getFeed_200():
    nb=200
    feed=getFeed(nb)

    assert isinstance(feed, list)
    assert len(feed) == 1

    article=feed[0]
    assert isinstance(article.id, str)
    assert article.id[:17]=="http://arxiv.org/"
    assert isinstance(article.title, str)
    assert isinstance(article.published_parsed,struct_time )
    assert isinstance(article.updated_parsed, struct_time)
    assert isinstance(article.authors, list)
    assert isinstance(article.arxiv_primary_category['term'], str)
    assert isinstance(article.tags, list)
    assert isinstance(article.summary, str)









