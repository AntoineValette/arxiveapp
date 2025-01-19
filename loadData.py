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
    categories = article.primary_cat+str([(dcat['term']) for dcat in article.secondary_cat])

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

'''
# test
resultats = session.query(arXiv).all() # Exécution de la requête SELECT *
for document in resultats: # Affichage des résultats
    s = f"Id : {document.Id}\n"
    s += f"Title : {document.Title}\n"
    s += f"Publication Date : {document.Publication_Date}\n"
    s += f"Update Date : {document.Update_Date}\n"
    s += f"Authors : {document.Authors}\n"
    s += f"Primary Category : {document.Categories}\n"
    s += f"Summary : {document.Summary}...\n"  # extrait du résumé
    print(s)
'''

# Fermeture de la session
#session.close()





