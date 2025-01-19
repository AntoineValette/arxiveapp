import requests
import feedparser
from datetime import datetime
from time import mktime
from Article import Article
import re


def getFeed():
    '''renvoie une liste de dictionnaire des papiers de recherche sur
    l'IA, le computer vision et le machine learning issue de arXiv.org'''

    #Base de l'url pour la requete
    base_url = 'http://export.arxiv.org/api/query?'

    #Paramètres de recherche
        ## catégories : AI, computer vision or machine learning
    query_cat='search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG'
        ##start et max
    query_param='&start=0&max_results=10'
        ## sort by submittedDate descending
    query_sort='&sortBy=submittedDate&sortOrder=descending'

    #construction de l'url de la requête
    url=base_url+query_cat+query_param+query_sort

    # effectuer la requete avec le package requests
    r = requests.get(url)

    #parsing avec le package feedparser
    feed = feedparser.parse(r.content)

    return feed.entries

def feedToArticles(feed):
    '''renvoie une liste d'articles contenue dans la feed'''
    articles =[]

    for entry in feed :
        #transformation des dates
        publishedDate = datetime.fromtimestamp(mktime(entry.published_parsed))
        updateDate = datetime.fromtimestamp(mktime(entry.updated_parsed))
        # traiter le résumé
        summary = re.sub(r'\\[nrt]', ' ', entry.summary)  # remplace \n, \t, etc. par des espaces
        summary = summary.replace("\\", "")  # supprime les barres obliques inverses
        summary = re.sub(r'\s+', ' ', summary)  # remplace plusieurs espaces par un seul

        a = Article(entry.id,
                    entry.title,
                    publishedDate,
                    updateDate,
                    entry.authors,
                    entry.arxiv_primary_category['term'],
                    entry.tags,
                    entry.summary)

        articles.append(a)

    return articles


def printFeed(feed):
    '''print les différentes infos de chaque document de la feed en argument'''
    articles=feedToArticles(feed)
    [print(article) for article in articles]


#if __name__ == "__main__":
    #print(getFeed()[0])
    #printFeed(getFeed())
