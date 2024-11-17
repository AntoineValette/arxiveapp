from fastapi import FastAPI
from fastapi import HTTPException

import logging
import functools
import random

from Modele_Table_ArXiv import arXiv

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# Connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

#affichage lisible pour les requêtes
def formatArticles():
    """Retourne une liste d'articles sous une forme structurée et propre."""
    articles_list = []
    for article in session.query(arXiv).order_by(arXiv.Id):
        # Convertir les objets datetime en chaînes de caractères
        publication_date = article.Publication_Date_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Publication_Date_Date else None
        update_date = article.Update_Date_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Update_Date_Date else None

        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": article.Publication_Date,
            "Publication_Date_Date": publication_date,
            "Update_Date": article.Update_Date,
            "Update_Date_Date": update_date,
            "Authors": article.Authors,  # Assurez-vous qu'il est bien manipulé
            "Categories": article.Categories,  # Idem
            "Summary": article.Summary
        })
    return articles_list

#création app
app = FastAPI()

# Configurer un logger pour enregistrer les erreurs
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)


def manageErrors(f):
    """Decorateur pour gestion les exceptions dans les routes"""
    @functools.wraps(f)
    def function(*args, **kwargs):
        try:
            # Appeler la fonction originale
            return f(*args, **kwargs)
        except Exception as e:
            # Log de l'erreur pour diagnostic
            logger.error(f"Erreur lors de l'exécution de {f.__name__} avec args={args}, kwargs={kwargs}. Détails : {e}")

            # Lever une exception HTTP standard avec un message clair
            raise HTTPException(
                status_code=500,
                detail=f"Une erreur interne s'est produite : {str(e)}"
            )
    return function

@app.get("/")
@manageErrors
def root():
    """Retourne Hello World"""
    if random.randint(0,100)>50 : #aléatoirement on génère une erreur pour simuler une erreur
        raise ValueError("simulation d'une erreur")
    return 'hello world'

@app.get("/articles")
@manageErrors
def get_articles():
    """Retourne tous les articles en format JSON
    CONSEIL : télécharger une extension JSON Viewer sur le navigateur"""
    try:
        # Essayer de récupérer les articles
        articles = formatArticles()

        # Vérifier si aucun article n'est trouvé
        if not articles:
            return {"message": "No articles found."}

        # Retourner les articles
        return {"articles": articles}

    except Exception as e:
        # Afficher les détails de l'erreur
        return {"error": f"PROBLEME | exception is : {str(e)}"}

@app.get("/count_articles")
@manageErrors
def count_articles():
    """Retourne le nombre d'articles dans la base de données"""
    return {"count": session.query(arXiv).count()}

@app.get("/art")
@manageErrors
def get_art():
    """Retourne tous les articles en utilisant formatArticles pour structurer les données."""
    articles = formatArticles()
    return {"articles": articles}