from fastapi import FastAPI
from fastapi import HTTPException

import logging
import functools
import random

from Modele_Table_ArXiv import arXiv
from script_categories import getValidCategories

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy import or_

import loadData

#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

'''
#affichage lisible pour les requêtes
def formatArticles(query):
    """Retourne une liste d'articles sous une forme structurée et propre."""
    articles_list = []
    for article in query:
        #convertir les objets datetime en chaînes de caractères
        publication_date = article.Publication_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Publication_Date else None
        update_date = article.Update_Date.strftime("%Y-%m-%d %H:%M:%S") if article.Update_Date else None

        articles_list.append({"Id": article.Id,
            "Title": article.Title,
            "Publication_Date": publication_date,
            "Update_Date": update_date,
            "Authors": article.Authors,
            "Categories": article.Categories,  # Idem
            "Summary": article.Summary
        })
    return articles_list
'''

#création app
app = FastAPI()

#logger pour enregistrer les erreurs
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


def checkPages(f):
    """Décorateur pour gérer les exceptions des pages et nb d'items par page"""
    @functools.wraps(f)
    def wrapper(*args, page: int = 1, per_page: int = 10, **kwargs):
        if page < 1 or per_page < 1:  # Vérification que page et per_page sont positifs
            raise HTTPException(
                status_code=422,
                detail="Les paramètres 'page' et 'per_page' doivent être supérieurs ou égaux à 1."
            )
        #renvoie fonction d'origine avec les arguments validés
        return f(*args, page=page, per_page=per_page, **kwargs)
    return wrapper


@app.get("/")
@manageErrors
def root():
    """Retourne Hello World"""
    return 'hello world'


@app.get("/articles/all")
@manageErrors
def get_articles_all():
    """Retourne tous les articles sans pagination
    CONSEIL : télécharger une extension JSON Viewer sur le navigateur"""
    #requête pour récupérer les articles
    query=session.query(arXiv).order_by(arXiv.Id)
    articles = loadData.formatArticles(query)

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
    return {"nb articles extraits de arXiv": nbArticles}

#on va chercher les catégories valides pour la suite
validCategories=getValidCategories()


'''
@app.get("/articles/")
@manageErrors
@checkPages
def get_articles(page: int = 1, per_page: int = 10, category: str = None):
    """Retourne les articles avec pagination :
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)
    - category : catégorie à filtrer (facultatif)

    Pour tester : http://127.0.0.1:8000/articles/?page=5&per_page=10&category=cs.AI
    """

    # verifier catégorie valide
    if category :
        if category not in validCategories:
            return {"message": f"category {category} invalid, try one of these : {validCategories}"}
        else :
            # Recherche avec le filtre sur la catégorie
            query = session.query(arXiv).filter(arXiv.Categories.like(f"%{category}%")).order_by(arXiv.Id)
    else :
        query = session.query(arXiv).order_by(arXiv.Id)

    # pagination
    nbArticles = query.count()
    pageMax = (nbArticles + per_page - 1) // per_page  # Nombre total de pages
    if page > pageMax:
        raise ValueError("La page demandée est supérieure au nb de pages.")

    # Récupération des articles paginés
    offset = (page - 1) * per_page
    paginatedArticles = query.offset(offset).limit(per_page).all()
    if not paginatedArticles:
        return {"message": "No articles found for the specified page and filter."}

    # Utilisation de formatArticles pour structurer les articles
    articles_list = formatArticles(paginatedArticles)

    # Retourner les articles avec infos de pagination
    return {
        "total_articles": nbArticles,
        "current_page": page,
        "per_page": per_page,
        "categories": category,
        "total_pages": (nbArticles + per_page - 1) // per_page,  # calcul le nombre total de pages
        "articles": articles_list,
    }
'''
@app.get("/articles2/")
@manageErrors
@checkPages
def get_articles2(page: int = 1, per_page: int = 10, category: str = None):
    """Retourne les articles avec pagination :
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)
    - category : catégorie(s) à filtrer (facultatif, séparées par des virgules)

    Pour tester : http://127.0.0.1:8000/articles2/?page=5&per_page=10&category=cs.AI,cs.CV
    """

    if category:
        # Si plusieurs catégories sont spécifiées, les séparer et les nettoyer
        categories_list = [cat.strip() for cat in category.split(',')]

        # Vérification que toutes les catégories sont valides
        invalid_categories = [cat for cat in categories_list if cat not in validCategories]
        if invalid_categories:
            raise ValueError(f"category {category} invalid, try one of these : {validCategories}")
        else :
            # Filtrer sur les catégories spécifiées (ou dans l'une d'elles)
            query = session.query(arXiv).filter(or_(*[arXiv.Categories.like(f"%{cat}%") for cat in categories_list]))
    else :
        query = session.query(arXiv) # Requête de base

    # Pagination
    nbArticles = query.count()
    if nbArticles <= 0:
        raise ValueError(f"No articles found for the specified page and filter. nbArticles = : {nbArticles}")
    pageMax = (nbArticles + per_page - 1) // per_page  # Nombre total de pages
    if page > pageMax:
        raise ValueError(f"La page demandée est supérieure au nb de pages. Nb de pages : {pageMax}")

    # Récupération des articles paginés
    offset = (page - 1) * per_page
    paginatedArticles = query.offset(offset).limit(per_page).all()

    if not paginatedArticles: #just in case
        raise ValueError("No articles found for the specified page and filter.")

    # Utilisation de formatArticles pour structurer les articles
    articles_list = formatArticles(paginatedArticles)

    # Retourner les articles avec infos de pagination
    return {
        "total_articles": nbArticles,
        "current_page": page,
        "per_page": per_page,
        "categories": category,
        "total_pages": pageMax,  # Calcul du nombre total de pages
        "articles": articles_list,
    }


@app.get("/articles/{category}")
@manageErrors
@checkPages
def get_articles_by_category(category: str,page: int = 1,per_page: int = 10):
    """Retourne les articles avec pagination pour une catégorie spécifique :
    - category : catégorie à filtrer (obligatoire dans l'URL)
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)

    pour tester  : http://127.0.0.1:8000/articles/cs.AI?page=1&per_page=10
    """

    #verifier catégorie valide
    if category:
        # Si plusieurs catégories sont spécifiées, les séparer et les nettoyer
        categories_list = [cat.strip() for cat in category.split(',')]

        # Vérification que toutes les catégories sont valides
        invalid_categories = [cat for cat in categories_list if cat not in validCategories]
        if invalid_categories:
            raise ValueError(f"category {category} invalid, try one of these : {validCategories}")
        else:
            # Filtrer sur les catégories spécifiées (ou dans l'une d'elles)
            query = session.query(arXiv).filter(or_(*[arXiv.Categories.like(f"%{cat}%") for cat in categories_list]))
    else:
        query = session.query(arXiv)  # Requête de base

    #pagination
    nbArticles = query.count()
    pageMax = (nbArticles + per_page - 1) // per_page  # Nombre total de pages
    if page > pageMax:
        raise ValueError("La page demandée est supérieure au nb de pages.")

    #Récupération des articles paginés
    offset = (page - 1) * per_page
    paginatedArticles = query.offset(offset).limit(per_page).all()
    if not paginatedArticles:
        return {"message": "No articles found for the specified page and filter."}

    #Utilisation de formatArticles pour structurer les articles
    articles_list = formatArticles(paginatedArticles)

    #Retourner les articles avec infos de pagination
    return {
        "total_articles": nbArticles,
        "current_page": page,
        "per_page": per_page,
        "categories": category,
        "total_pages": pageMax,
        "articles": articles_list,
    }


@app.get("/count_by_category")
@manageErrors
def count_by_category(page: int = 1,per_page: int = 10):
    """Retourne le nombre d'articles par catégorie"""

    #on récupère tous les articles avec leurs catégories sous forme de liste
    articles = session.query(arXiv).all()

    #dictionnaire pour stocker le nombre d'articles par catégorie
    category_count = {}

    #parcourir chaque article et ajouter les sous-catégories à un dictionnaire
    for article in articles:
        # Enlever les caractères indésirables avant de diviser les catégories
        categories_str = article.Categories.replace("'", "").replace("[", "").replace("]", "").replace(";", "")
        # Diviser les catégories par des virgules
        categories = categories_str.split(',')

        # Traiter chaque catégorie
        for category in categories:
            category = category.strip()  #enleve les espaces inutiles
            if category in validCategories:  # Vérifier si la catégorie est valide
                if category in category_count:
                    category_count[category] += 1
                else:
                    category_count[category] = 1

    # Formatage des résultats dans une liste de dictionnaires
    result = [{"category": category, "article_count": count} for category, count in category_count.items()]

    # Retourner les résultats
    return {"categories": result}



