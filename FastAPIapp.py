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
def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée et propre."""
    articles_list = []
    for article in query:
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
    # Récupérer les articles
    query=session.query(arXiv).order_by(arXiv.Id)
    articles = formatArticles(query)

    # Vérifier le cas où aucun article ne serait trouvé
    if not articles:
        return {"message": "No articles found."}

    # Retourner les articles
    return {"articles": articles}

@app.get("/count_articles")
@manageErrors
def count_articles():
    """Retourne le nombre d'articles dans la base de données"""
    return {"count": session.query(arXiv).count()}

@app.get("/articles2")
@manageErrors
def get_articles2(page: int = 1, per_page: int = 10):
    """Retourne les articles avec support de pagination.
    page : numéro de la page (par défaut 1)
    per_page : nombre d'articles par page (par défaut 10)

    Pour tester : http://127.0.0.1:8000/articles2?page=2&per_page=3
    """

    # Calcul des limites pour la pagination
    offset = (page - 1) * per_page

    # Récupérer les articles paginés
    total_articles = session.query(arXiv).count()  # Nombre total d'articles
    query_paginated = (
        session.query(arXiv)
        .order_by(arXiv.Id)
        .offset(offset)
        .limit(per_page)
        .all()
    )
    articles = formatArticles(query_paginated)

    # Vérifier si aucun article n'est trouvé
    if not articles:
        return {"message": "No articles found for this page."}

    # Retourner les articles avec métadonnées de pagination
    return {
        "total_articles": total_articles,
        "current_page": page,
        "per_page": per_page,
        "total_pages": (total_articles + per_page - 1) // per_page,  # Calculer le nombre total de pages
        "articles": articles,
    }