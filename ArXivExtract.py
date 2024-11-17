import requests
import feedparser
from datetime import datetime
from time import mktime

def arxivExtract():
    '''renvoie une liste de dictionnaire des papiers de recherche sur
    l'IA, le computer vision et le machine learning issue de arXiv.org'''

    # base de l'url pour la requete
    base_url = 'http://export.arxiv.org/api/query?'

    #Paramètres de recherche
        ## catégories : AI, computer vision or machine learning
    query_cat='search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG'
        ##start et max
    query_param='&start=0&max_results=100'
        ## sort by submittedDate descending
    query_sort='&sortBy=submittedDate&sortOrder=descending'

    #construction de l'url de la requête
    url=base_url+query_cat+query_param+query_sort

    # effectuer la requete avec le package requests
    r = requests.get(url)

    #parsing avec le package feedparser
    feed = feedparser.parse(r.content)

    return feed.entries


def printSingleEntry(entry):
    '''print les différentes infos d'un unique document de la feed en argument'''
    print(entry)
    print(f"Id : {entry.id}")
    print(f"Title : {entry.title}")
    print(f"Publication Date : {entry.published}")
    publishedDate = datetime.fromtimestamp(mktime(entry.published_parsed))
    print(f"Publication Date (format Date) : {publishedDate}")
    print(f"Update Date : {entry.updated}")
    updateDate = datetime.fromtimestamp(mktime(entry.updated_parsed))
    print(f"Update Date (format Date) : {updateDate}")
    print(f"Authors : {', '.join(author.name for author in entry.authors)}")
    print(f"Primary Category : {entry.arxiv_primary_category['term']}")
    print(f"Secondary Categories : {', '.join(cat['term'] for cat in entry.tags)}")
    print(f"Summary : {entry.summary[:100]}...")  # extrait du résumé

def printFeed(feed):
    '''print les différentes infos de chaque document de la feed en argument'''
    [printSingleEntry(entry) for entry in feed]

#if __name__ == "__main__":
    #print(arxivExtract()[0])
    #printFeed(arxivExtract())
