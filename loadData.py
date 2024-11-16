import ArXivExtract

from datetime import datetime
from time import mktime

import os

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

from fastapi import FastAPI
from fastapi.responses import JSONResponse

#création app
app = FastAPI()

#Supprimez le fichier de base de données s'il existe déjà
if os.path.exists("AI.db"):
   os.remove("AI.db")

# Connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)

# Créer une session
Session = sessionmaker(bind=engine)
session = Session()


#classe de base sur laquelle on fait hériter les tables
Base = declarative_base()
#configuration de la table à créer
class arXiv(Base):
    __tablename__ = 'arXiv'
    Id = Column(String, primary_key=True)
    Title = Column(String)
    Publication_Date= Column(String)
    Publication_Date_Date= Column(DateTime)
    Update_Date = Column(String)
    Update_Date_Date= Column(DateTime)
    Authors = Column(String)
    Categories= Column(String)
    Summary = Column(String)

#création de la base
Base.metadata.create_all(engine)

#ajout des infos à la base git
for doc in ArXivExtract.arxivExtract():
    authors = str([",".join(str(value) for value in author.values()) for author in doc["authors"]])
    categories=str([(dcat['term']) for dcat in doc["tags"]])
    document = arXiv(Id=doc["id"],
                     Title=doc["title"],
                     Publication_Date=doc["published"],
                     Publication_Date_Date = datetime.fromtimestamp(mktime(doc["published_parsed"])),
                     Update_Date=doc["updated"],
                     Update_Date_Date=datetime.fromtimestamp(mktime(doc["updated_parsed"])),
                     Authors=authors,
                     Categories=categories,
                     Summary=doc['summary']
                     )
                    # Primary_Category = doc["category"],

    session.add(document)

session.commit()

#affichage lisible pour les requêtes
def formatArticles():
    """Retourne une liste d'articles sous une forme structurée et propre."""
    articles_list = []
    for article in session.query(arXiv).order_by(arXiv.Id):
        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": article.Publication_Date,
            #"Publication_Date_Date": article.Publication_Date_Date,    # les dates ne sont pas sérialisables
            "Update_Date": article.Update_Date,
            #"Update_Date_Date": article.Update_Date_Date,      # les dates ne sont pas sérialisables
            "Authors": article.Authors,  # Assurez-vous qu'il est bien manipulé
            "Categories": article.Categories,  # Idem
            "Summary": article.Summary
        })
    return articles_list


#querying
if __name__ == "__main__":
    print(formatArticles())

@app.get("/")
def root():
    return 'hello world'

@app.get("/articles")
def get_articles():
    """Retourne tous les articles en format JSON
    CONSEIL : télécharger une extension JSON Viewer sur le navigateur"""
    try:
        # Essayer de récupérer les articles
        articles = formatArticles()

        # Vérifier si aucun article n'est trouvé
        if not articles:
            return JSONResponse(content={"message": "No articles found."},status_code=200)

        # Retourner les articles en format JSON
        return JSONResponse(content=articles, media_type="application/json")

    except Exception as e:
        # Afficher les détails de l'erreur
        return {"error": "PROBLEME | exception is : "}

@app.get("/count_articles")
def count_articles():
    """Retourne le nombre d'articles dans la base de données pour debug."""
    return {"count": session.query(arXiv).count()}
