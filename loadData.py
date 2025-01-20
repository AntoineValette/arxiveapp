from random import random

import ArXivExtract
from Modele_Table_ArXiv import arXiv, Base
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
import re
from Article import Article


#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
#création de la base (si elle n'existe pas)
Base.metadata.create_all(engine)
#création une session
Session = sessionmaker(bind=engine)
session = Session()
#création de la base
Base.metadata.create_all(engine)


def loadData():
    #suppression le fichier de base de données s'il existe déjà
    if os.path.exists("AI.db"):
        os.remove("AI.db")
    #ajout des infos à la base de données

    try:
        articles_a_charger=ArXivExtract.getFeed()
        for article in ArXivExtract.feedToArticles(articles_a_charger):
            # Extraire un identifiant simple depuis l'URL de l'article
            simple_id = article.id.split('/')[-1]  # Obtient la dernière partie de l'URL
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

            document = arXiv(Id=simple_id,
                             Title=title,
                             Publication_Date=str(article.pub_date),
                             Update_Date=str(article.update_date),
                             Authors=authors,
                             Categories=categories,
                             Summary=summary
                             )
            session.add(document)
        session.commit()

    except Exception as e:
        #session.rollback()  # Annuler la transaction en cas d'erreur
        print(f"Erreur lors de l'ajout des articles: {str(e)}")




print("good here")

# Fermeture de la session
#session.close()





