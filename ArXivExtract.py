import requests
import feedparser

# Base api query url
base_url = 'http://export.arxiv.org/api/query?'

#Paramètres de recherche
    ## catégories : AI, computer vision or machine learning
query_cat='search_query=cat:cs.AI+OR+cat:cs.CV+OR+cat:cs.LG'
    ##start et max
query_param='&start=0&max_results=2'
    ## sort by submittedDate descending
query_sort='&sortBy=submittedDate&sortOrder=descending'

#construction de l'url de la requête
url=base_url+query_cat+query_param+query_sort

# effectuer la requete avec le package requests
r = requests.get(url)

#afficher l'url et la réponse (format Atom) pour debugging
print(url)
#print(r.text)

#parsing avec le package feedparser
feed = feedparser.parse(r.content)

# Afficher les titres des articles
for entry in feed.entries:
    print(f"Id: {entry.id}")
    print(f"Title: {entry.title}")
    #print(f"Catégorie(s): {entry.category term}")
    print(f"date publication:{entry.published}")
    print(f"date maj:{entry.updated}")
    print(f"Authors: {', '.join(author.name for author in entry.authors)}")
    print(f"Summary: {entry.summary[:500]}...")  # Afficher un extrait du résumé