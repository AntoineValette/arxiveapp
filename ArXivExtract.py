import requests
import feedparser
from datetime import datetime
from time import mktime, struct_time
from Article import Article
from fastapi import HTTPException
from time  import struct_time


def getFeed(nb: int):
    if 0<nb<200:
        """
        renvoie une liste de nb dictionnaires des papiers de recherche sur
        l'IA, le computer vision et le machine learning issue de arXiv.org
        """

        #Base de l'url pour la requete
        base_url = 'http://export.arxiv.org/api/query?'

        #Paramètres de recherche
            ## catégories : AI, computer vision or machine learning
        query_cat='search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG'
            ##start et max
        query_param=f'&start=0&max_results={nb}'
            ## sort by submittedDate descending
        query_sort='&sortBy=submittedDate&sortOrder=descending'

        #construction de l'url de la requête
        url=base_url+query_cat+query_param+query_sort

        try :
            # effectuer la requete avec le package requests
            r = requests.get(url)

            #parsing avec le package feedparser
            feed = feedparser.parse(r.content)

            return feed.entries
        except Exception as e:
            print(f"Erreur lors du traitement des articles: {str(e)}")
            return None
    else :
        return getFeed(1) #valeur par défaut


def feedToArticles(feed):
    """
    renvoie une liste d'articles contenue dans la feed
    """
    articles =[]
    try:
        for entry in feed :
            #transformation des dates
            publishedDate = datetime.fromtimestamp(mktime(entry.published_parsed))
            updateDate = datetime.fromtimestamp(mktime(entry.updated_parsed))

            a = Article(entry.id, # laisser id en miniscule
                        entry.title,
                        publishedDate,
                        updateDate,
                        entry.authors,
                        entry.tags,
                        entry.summary)

            articles.append(a)

        return articles
    except Exception as e:
        print(e)
        raise HTTPException(status_code=404, detail=f"la feed n'est pas convertible en liste d'articles. Erreur : {e}")


def printFeed(feed):
    """
    affiche les différentes infos de chaque document de la feed en argument
    """
    try:
        articles=feedToArticles(feed)
        [print(article) for article in articles]
    except Exception as e:
        print(e)
        raise HTTPException(status_code=404, detail=f"la feed n'est pas au bon format. Erreur : {e}")


#getFeed(1)
