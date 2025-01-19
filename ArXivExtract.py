import requests
import feedparser
from datetime import datetime
from time import mktime
from Article import Article


def arxivExtract():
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



def printFeed(feed):
    '''print les différentes infos de chaque document de la feed en argument'''
    for entry in feed :
        publishedDate = datetime.fromtimestamp(mktime(entry.published_parsed))
        updateDate = datetime.fromtimestamp(mktime(entry.updated_parsed))

        a = Article(entry.id,
                    entry.title,
                    publishedDate,
                    updateDate,
                    entry.authors,
                    entry.arxiv_primary_category['term'],
                    entry.tags,
                    entry.summary[:100])
        print(a)

'''
if __name__ == "__main__":
    #print(arxivExtract()[0])
    printFeed(arxivExtract())
'''