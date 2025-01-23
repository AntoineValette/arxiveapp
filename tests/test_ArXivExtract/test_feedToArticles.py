from ArXivExtract import getFeed, feedToArticles
from Article import Article
from time import struct_time

def test_feedToArticles():
    feed=getFeed(1)

    articles=feedToArticles(feed)
    assert isinstance(articles, list)
    assert len(articles) == 1

    entry = articles[0]
    assert isinstance(entry, Article)

def test_feedToArticles_Empty():
    feed=[]
    articles=feedToArticles(feed)
    assert isinstance(articles, list)
    assert len(articles) == 0