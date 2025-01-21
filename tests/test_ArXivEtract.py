from curses.ascii import isprint

from ArXivExtract import getFeed, feedToArticles, printFeed
from time import struct_time
from Article import Article

def test_getFeed():
    nb=20
    feed=getFeed(nb)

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

def test_feedToArticles():
    feed=getFeed(1)

    articles=feedToArticles(feed)
    assert isinstance(articles, list)
    assert len(articles) == 1

    entry = articles[0]
    assert isinstance(entry, Article)

def test_feedToArticles_Empty():
    feed=getFeed(0)

def test_printFeed(capfd):
    feed = getFeed(3)
    articles=feedToArticles(feed)

    s=""
    for article in articles:
        s=s+str(article)+"\n"

    printFeed(feed)

    # Capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == s

def test_printFeed_empty(capfd):
    feed=[]
    printFeed(feed)

    # Capture the output printed to stdout.
    out, err = capfd.readouterr()
    assert out == ""





