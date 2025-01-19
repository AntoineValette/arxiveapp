import ArXivExtract
from Modele_Table_ArXiv import arXiv, Base
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import re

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
    authors = str([",".join(str(value) for value in author.values()) for author in article.authors])
    categories = str([(dcat['term']) for dcat in article.secondary_cat])

    document = arXiv(Id=article.id,
                     Title=article.title,
                     Publication_Date=article.pub_date,
                     Update_Date=article.update_date,
                     Authors=authors,
                     Categories=categories,
                     Summary=article.summary
                     )
    session.add(document)

session.commit()


def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée (JSON) et propre."""
    articles_list = []
    for article in query:
        #convertir les objets datetime en chaînes de caractères
        publication_date = article.Publication_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Publication_Date else None
        update_date = article.Update_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Update_Date else None

        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": article.Publication_Date,
            "Update_Date": article.Update_Date,
            "Authors": article.Authors,
            "Categories": article.Categories,
            "Summary": article.Summary
        })
    return articles_list

#test
#query = session.query(arXiv).all() # Exécution de la requête SELECT *
#for article in formatArticles(query):
  #  print(article)

# Fermeture de la session
#session.close()





