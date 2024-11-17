from fastapi import FastAPI
from fastapi import HTTPException

import logging
import functools
import random

from Modele_Table_ArXiv import arXiv

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy import func

#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

#affichage lisible pour les requêtes
def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée et propre."""
    articles_list = []
    for article in query:
        #convertir les objets datetime en chaînes de caractères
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

#configurer un logger pour enregistrer les erreurs
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)


def manageErrors(f):
    """Decorateur pour gestion les exceptions dans les routes"""
    @functools.wraps(f)
    def function(*args, **kwargs):
        try:
            #appel la fonction originale
            return f(*args, **kwargs)
        except Exception as e:
            #Log de l'erreur pour diagnostic
            logger.error(f"Erreur lors de l'exécution de {f.__name__} avec args={args}, kwargs={kwargs}. Détails : {e}")

            #exception HTTP standard avec un message clair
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

@app.get("/articles_all")
@manageErrors
def get_articles_all():
    """Retourne tous les articles en format JSON
    CONSEIL : télécharger une extension JSON Viewer sur le navigateur"""
    #requête pour récupérer les articles
    query=session.query(arXiv).order_by(arXiv.Id)
    articles = formatArticles(query)

    #vérifie le cas où aucun article ne serait trouvé
    if not articles:
        return {"message": "No articles found."}

    #renvoie les articles
    return {"articles": articles}

@app.get("/count_articles")
@manageErrors
def count_articles():
    """Retourne le nombre d'articles dans la base de données"""
    nbArticles=session.query(arXiv).count()
    return {"count": nbArticles}

@app.get("/articles")
@manageErrors
def get_articles(page: int = 1, per_page: int = 10, categories: str = None):
    """Retourne les articles avec pagination et possibilité de filtrer par catégories :
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)
    - categories : filtre sur les catégories, sous forme de chaîne séparée par des virgules (optionnel)

    pour tester : http://127.0.0.1:8000/articles2?page=1&per_page=1&categories=cs.LG
    """

    #calcul un offset pour la pagination
    offset = (page - 1) * per_page

    #requête de base
    query = session.query(arXiv).order_by(arXiv.Id)

    #ajoute des filtres à la requête si besoin
    if categories:
        categories_list = [cat.strip() for cat in categories.split(',')]
        query = query.filter(arXiv.Categories.in_(categories_list))

    #compte nombre total d'articles après filtrage
    nbArticles = query.count()

    #requête les articles avec filtres
    paginatedArticles = query.offset(offset).limit(per_page).all()

    # Vérifier si aucun article n'est trouvé
    if not paginatedArticles:
        return {"message": "No articles found for the specified page and filter."}

    # Utilisation de formatArticles pour structurer les articles
    articles_list = formatArticles(paginatedArticles)

    # Retourner les articles avec infos de pagination
    return {
        "total_articles": nbArticles,
        "current_page": page,
        "per_page": per_page,
        "total_pages": (nbArticles + per_page - 1) // per_page,  #calcul le nombre total de pages
        "articles": articles_list,
    }

from sqlalchemy import func
from sqlalchemy.orm import aliased

@app.get("/articles_by_category")
@manageErrors
def get_articles_by_category():
    """Retourne le nombre d'articles par catégorie"""

    #on récupère tous les articles avec leurs catégories sous forme de liste
    articles = session.query(arXiv).all()

    #dictionnaire pour stocker le nombre d'articles par catégorie
    category_count = {}

    #parcourir chaque article et ajouter les sous-catégories à un dictionnaire
    for article in articles:
        # Enlever les caractères indésirables avant de diviser les catégories
        categories_str = article.Categories.replace("'", "").replace("[", "").replace("]", "")
        # Diviser les catégories par des virgules
        categories = categories_str.split(',')

        # Traiter chaque catégorie
        for category in categories:
            category = category.strip()  #enleve les espaces inutiles
            if category in category_count:
                category_count[category] += 1
            else:
                category_count[category] = 1

    # Formatage des résultats dans une liste de dictionnaires
    result = [{"category": category, "article_count": count} for category, count in category_count.items()]

    # Retourner les résultats
    return {"categories": result}