"""
ArXivExtract Module
===================

Ce module est responsable de l'extraction, du traitement et de la gestion des articles
provenant du flux RSS/Atom d'ArXiv. Il inclut des fonctionnalités pour récupérer les
données, les parser, et les afficher
"""

from datetime import datetime
from time import mktime

import feedparser
import requests
from fastapi import HTTPException
from requests.exceptions import RequestException

from Article import Article


def getFeed(nb: int):
    """
    renvoie une liste de nb dictionnaires des papiers de recherche sur
    l'IA, le computer vision et le machine learning issue de arXiv.org
    """
    if 0 < nb < 200:
        # print(f"nb: {nb}")

        # Base de l'url pour la requete
        base_url = "http://export.arxiv.org/api/query?"

        # Paramètres de recherche
        ## catégories : AI, computer vision or machine learning
        query_cat = "search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG"
        ##start et max
        query_param = f"&start=0&max_results={nb}"
        ##sort by submittedDate descending
        query_sort = "&sortBy=submittedDate&sortOrder=descending"

        # construction de l'url de la requête
        url = base_url + query_cat + query_param + query_sort

        try:
            # effectuer la requete avec le package requests
            r = requests.get(url, timeout=60)  # timeout en secondes
            r.raise_for_status()

            # parsing avec le package feedparser
            feed = feedparser.parse(r.content)

            return feed.entries
        except Exception as e:
            raise HTTPException(
                status_code=500, detail="Erreur inattendue avec GetFeed"
            ) from e
    else:
        return getFeed(1)  # valeur par défaut


def feedToArticles(feed):
    """
    renvoie une liste d'articles contenue dans la feed
    """
    articles = []
    try:
        for entry in feed:
            if not hasattr(entry, "id"):
                raise HTTPException(
                    status_code=404,
                    detail="la feed n'est pas convertible en liste d'articles : 'id' manquant",
                )
            if not hasattr(entry, "published_parsed"):
                raise HTTPException(
                    status_code=404,
                    detail="la feed n'est pas convertible en liste d'articles : 'published_parsed' manquant",
                )
            if not hasattr(entry, "updated_parsed"):
                raise HTTPException(
                    status_code=404,
                    detail="la feed n'est pas convertible en liste d'articles : 'updated_parsed' manquant",
                )

            # transformation des dates
            publishedDate = str(datetime.fromtimestamp(mktime(entry.published_parsed)))
            updateDate = str(datetime.fromtimestamp(mktime(entry.updated_parsed)))
            list_authors = []
            for author in entry.authors:
                list_authors.append(str(author["name"]))
            list_cats = []
            for cat in entry.tags:
                list_cats.append(str(cat["term"]))

            a = Article(
                entry.id,  # laisser id en miniscule
                entry.title,
                publishedDate,
                updateDate,
                str(list_authors),
                str(list_cats),
                entry.summary,
            )

            articles.append(a)
            # print(a)
        return articles
    except RequestException as e:
        # print(e)
        raise HTTPException(status_code=404, detail=f"{str(e)}") from e


def printFeed(feed):
    """
    affiche les différentes infos de chaque document de la feed en argument
    """
    try:
        articles = feedToArticles(feed)
        [print(article) for article in articles]
    except Exception as e:
        # print nothing
        raise HTTPException(
            status_code=404, detail=f"la feed n'est pas au bon format. Erreur : {e}"
        ) from e


# print(feedToArticles(getFeed(1)))
