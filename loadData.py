from random import random

import ArXivExtract
from Modele_Table_ArXiv import arXiv, Base
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import re
from Article import Article

#suppression le fichier de base de données s'il existe déjà
if os.path.exists("AI.db"):
    os.remove("AI.db")

#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
#création de la base (si elle n'existe pas)
Base.metadata.create_all(engine)
#création une session
Session = sessionmaker(bind=engine)
session = Session()
#création de la base
Base.metadata.create_all(engine)

#ajout des infos à la base de données
for article in ArXivExtract.feedToArticles(ArXivExtract.getFeed()):
    #convertir les auteurs en string
    authors = str([",".join(str(value) for value in author.values()) for author in article.authors])
    #convertir categories en string
    categories = str([(dcat['term']) for dcat in article.secondary_cat])
    #traitement sur Title
    title = article.title.replace("\n ", "").replace("\r ", "").replace("\t ", "") # remplace \n, \t, etc. par des espaces
    #traitement sur  le résumé
    summary = re.sub(r'\\[nrt]', ' ', article.summary)  # remplace \n, \t, etc. par des espaces
    summary = summary.replace("\\", "")  # supprime les barres obliques inverses
    summary = re.sub(r'\s+', ' ', summary)  # remplace plusieurs espaces par un seul

    document = arXiv(Id=article.id,
                     Title=title,
                     Publication_Date=str(article.pub_date),
                     Update_Date=str(article.update_date),
                     Authors=authors,
                     Categories=categories,
                     Summary=summary
                     )
    session.add(document)

session.commit()


def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée (JSON) et propre."""
    articles_list = []
    for article in query:

        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": article.Publication_Date,
            "Update_Date": article.Update_Date,
            "Authors": article.Authors,
            "Categories": article.Categories,
            "Summary": article.Summary
        })
    return articles_list

print("good here")

#test
#query = session.query(arXiv).all() # Exécution de la requête SELECT *
#for article in formatArticles(query):
  #  print(article)
#convertir les auteurs en string


# test 2
article_id = "ABC"  # Remplace par l'ID que tu cherches
article = session.query(arXiv).filter(arXiv.Id == article_id).first()
if article:
    print(f"Article trouvé: {article.Title}")
else:
    print("Aucun article trouvé avec cet ID.")


# Fermeture de la session
#session.close()





