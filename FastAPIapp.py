from fastapi import FastAPI, Form, HTTPException

import logging
import functools
import os
from Modele_Table_ArXiv import arXiv, Base
import subprocess
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy import or_
import requests
from Query import formatArticles

#if os.path.exists("AI.db"):
 #   os.remove("AI.db")
  #  print("Database already exists")

if os.path.exists("AI.db"):
    print("Database already exists")
else :
    print("Database will be created")

#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=False)
#création de la base (si elle n'existe pas)
Base.metadata.create_all(engine)
#création une session
Session = sessionmaker(bind=engine)
session = Session()

#changement des droits
subprocess.run(["chmod", "660", "AI.db"])
print("Permissions changées en 660 pour AI.db.")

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

@app.post("/addarticle/")
@manageErrors
def add_article(
    Id: str = Form(...),
    Title: str = Form(...),
    Publication_Date: str = Form(...),  # Date sous forme de string
    Update_Date: str = Form(...),      # Date sous forme de string
    Authors: str = Form(...),
    Categories: str = Form(...),
    Summary: str = Form(...)
    ):
    try:
        # Vérifier si l'article existe déjà
        existing_article = session.query(arXiv).filter(arXiv.Id == Id).first()
        if existing_article:
            raise HTTPException(status_code=400, detail=f"L'article avec l'ID {Id} existe déjà.")

        # Créer un article avec les données récupérées via Form
        document = arXiv(
            Id=Id,
            Title=Title,
            Publication_Date=Publication_Date,
            Update_Date=Update_Date,
            Authors=Authors,
            Categories=Categories,
            Summary=Summary
        )

        # Ajouter le document à la session
        session.add(document)
        session.commit()  # Valider la transaction

        return {"message": "Article ajouté avec succès"}

    except Exception as e:
        session.rollback()  # Annuler la transaction en cas d'erreur
        raise HTTPException(status_code=400, detail=f"Erreur lors de l'ajout de l'article: {str(e)}")

@app.get("/articles/all")
@manageErrors
def get_articles_all():
    """Retourne tous les articles sans pagination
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
    return {"nb articles extraits de arXiv": nbArticles}


#on va chercher les catégories valides pour la suite
def getValidCategories():
    # on récupère tous les articles avec leurs catégories sous forme de liste
    articles = session.query(arXiv).all()

    #liste des catégories présentes dans les articles
    categories=[]

    # parcourir chaque article et ajouter les sous-catégories à un dictionnaire
    for article in articles:
        # Enlever les caractères indésirables avant de diviser les catégories
        categories_str = article.Categories.replace("'", "").replace("[", "").replace("]", "").replace(";", "").replace(" ","")
        # Diviser les catégories par des virgules
        catEntry=categories_str.split(',')

        for cat in catEntry:
            if cat not in categories:
                categories.append(cat)

    return categories

@app.get("/categories/")
@manageErrors
def get_categories():
    return getValidCategories()

@app.get("/articles/")
@manageErrors
@checkPages
def get_articles(page: int = 1, per_page: int = 10, category: str = None):
    """Retourne les articles avec pagination :
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)
    - category : catégorie(s) à filtrer (facultatif, séparées par des virgules)

    Pour tester : http://127.0.0.1:8000/articles/?page=5&per_page=10&category=cs.AI,cs.LG
                  http://127.0.0.1:8000/articles/?page=2&per_page=5&category=cs.AI,cs.CV
    """

    if category:
        # Si plusieurs catégories sont spécifiées, les séparer et les nettoyer
        categories_list = [cat.strip() for cat in category.split(',')]

        # Vérification que toutes les catégories sont valides
        invalid_categories = [cat for cat in categories_list if cat not in getValidCategories()]
        if invalid_categories:
            raise ValueError(f"category {category} invalid, try one of these : {getValidCategories()}")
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
                   http://127.0.0.1:8000/articles/cs.AI,cs.CV?page=2&per_page=5
    """

    #verifier catégorie valide
    if category:
        # Si plusieurs catégories sont spécifiées, les séparer et les nettoyer
        categories_list = [cat.strip() for cat in category.split(',')]

        # Vérification que toutes les catégories sont valides
        invalid_categories = [cat for cat in categories_list if cat not in getValidCategories()]
        if invalid_categories:
            raise ValueError(f"category {category} invalid, try one of these : {getValidCategories()}")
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
            if category in getValidCategories():  # Vérifier si la catégorie est valide
                if category in category_count:
                    category_count[category] += 1
                else:
                    category_count[category] = 1

    # Formatage des résultats dans une liste de dictionnaires
    result = [{"category": category, "article_count": count} for category, count in category_count.items()]

    # Retourner les résultats
    return {"categories": result}

@app.delete("/deletearticles/{article_id}")
@manageErrors
def delete_article(article_id: str):
    """
    Supprime un article à partir de son ID.
    """
    # Vérifier si l'article existe déjà
    existing_article = session.query(arXiv).filter(arXiv.Id == article_id).first()
    if not existing_article:
        raise HTTPException(status_code=404, detail=f"L'article avec l'ID {article_id} n'existe pas.")

    try:
        # Supprimer l'article de la session
        session.delete(existing_article)
        session.commit()
        return {"message": f"Article avec l'ID {article_id} supprimé avec succès."}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/deleteall/")
@manageErrors
def delete_all_articles():
    """
    Supprime tous les articles de la base.
    """
    try:
        # Supprime tous les enregistrements de la table arXiv
        deleted_count = session.query(arXiv).delete(synchronize_session=False)
        session.commit()
        return {"message": f"{deleted_count} articles supprimés avec succès."}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Erreur lors de la suppression de tous les articles : {str(e)}")


@app.put("/updatearticle/{article_id}")
@manageErrors
def update_article(
        article_id: str,
        Title: str = Form(...),
        Publication_Date: str = Form(...),
        Update_Date: str = Form(...),
        Authors: str = Form(...),
        Categories: str = Form(...),
        Summary: str = Form(...)
):
    """
    Met à jour un article existant à partir de son ID.
    """
    # Rechercher l'article existant par ID
    existing_article = session.query(arXiv).filter(arXiv.Id == article_id).first()
    if not existing_article:
        raise HTTPException(status_code=404, detail=f"L'article avec l'ID {article_id} n'existe pas.")

    try:
        # Mettre à jour les champs de l'article
        existing_article.Title = Title
        existing_article.Publication_Date = Publication_Date
        existing_article.Update_Date = Update_Date
        existing_article.Authors = Authors
        existing_article.Categories = Categories
        existing_article.Summary = Summary

        # Valider la transaction
        session.commit()
        return {"message": f"Article avec l'ID {article_id} mis à jour avec succès."}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Erreur lors de la mise à jour de l'article : {str(e)}")