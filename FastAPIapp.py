"""
FastAPIapp Module
===================

Ce module est responsable de toute l'app, c-a-d de tous les endpoints
NB : je n'ai pas réussi à le factoriser dans plusieurs fichiers
"""

import functools
import logging
import os
import subprocess
from typing import Dict, Optional

from fastapi import FastAPI, Form, HTTPException
from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker

from Modele_Table_ArXiv import ArXiv, Base
from Query import formatArticles

# if os.path.exists("AI.db"):
#  os.remove("AI.db")
#  print("Database already exists")

if os.path.exists("AI.db"):
    print("Database already exists")
else:
    print("Database will be created")

engine = create_engine(
    "sqlite:///AI.db", echo=False
)  # connexion à la base de données SQLite
Base.metadata.create_all(engine)  # création de la base (si elle n'existe pas)
Session = sessionmaker(bind=engine)  # création une session
session = Session()

# changement des droits
subprocess.run(["chmod", "660", "AI.db"])
print("Permissions changées en 660 pour AI.db.")

# création app
app = FastAPI()

# logger pour enregistrer les erreurs
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)


def manageErrors(f):
    @functools.wraps(f)
    def function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except HTTPException as he:
            # s'il y a déjà une HTTPException, on la relance inchangée
            raise he
        except Exception as e:
            # ici: toute autre exception inattendue
            logger.error(
                f"Erreur lors de l'exécution de {f.__name__} avec args={args}, kwargs={kwargs}. Détails : {e}"
            )
            raise HTTPException(
                status_code=500, detail=f"Une erreur interne s'est produite : {str(e)}"
            )

    return function


def checkPages(f):
    """Décorateur pour gérer les exceptions des pages et nb d'items par page"""

    @functools.wraps(f)
    def wrapper(*args, page: int = 1, per_page: int = 10, **kwargs):
        if page < 1 or per_page < 1:  # Vérification que page et per_page sont positifs
            raise HTTPException(
                status_code=422,
                detail="Les paramètres 'page' et 'per_page' doivent être supérieurs ou égaux à 1.",
            )
        # renvoie fonction d'origine avec les arguments validés
        return f(*args, page=page, per_page=per_page, **kwargs)

    return wrapper


@app.get("/")
@manageErrors
def root():
    """Retourne Hello World"""
    return "hello world"


@app.post("/addarticle/")
@manageErrors
def add_article(
    Id: str = Form(...),
    title: str = Form(...),
    pub_date: str = Form(...),
    update_date: str = Form(...),
    authors: str = Form(...),
    categories: str = Form(...),
    summary: str = Form(...),
):
    """
    permet d'ajouter un article (dont les attributs sont en paramètres) à la table arXiv
    """
    try:
        # Vérifier si l'article existe déjà
        existing_article = session.query(ArXiv).filter(ArXiv.Id == Id).first()
        if existing_article:
            raise HTTPException(
                status_code=400, detail=f"L'article avec l'ID {Id} existe déjà."
            )
        # création d'un article avec données récupérées via Form
        document = ArXiv(
            Id=Id,
            title=title,
            pub_date=pub_date,
            update_date=update_date,
            authors=authors,
            categories=categories,
            summary=summary,
        )
        # ajouter le doc à la session
        session.add(document)
        session.commit()  # Valider la transaction

        return {"message": "Article ajouté avec succès"}

    except Exception as e:
        session.rollback()  # Annuler la transaction en cas d'erreur
        raise HTTPException(status_code=400, detail=f"{str(e)}")


@app.get("/articles/all")
@manageErrors
def get_articles_all():
    """
    Retourne tous les articles sans pagination
    CONSEIL : télécharger une extension JSON Viewer sur le navigateur
    """
    # requête pour récupérer les articles
    query = session.query(ArXiv).order_by(ArXiv.Id)
    articles = formatArticles(query)
    # vérifie le cas où aucun article ne serait trouvé
    if not articles:
        return {"message": "No articles found."}
    # renvoie les articles
    return {"articles": articles}


@app.get("/count_articles")
@manageErrors
def count_articles():
    """Retourne le nombre d'articles dans la base de données"""
    try:
        nbArticles = session.query(ArXiv).count()
        return {"nb articles extraits de arXiv": nbArticles}
    except Exception:
        raise HTTPException(status_code=400, detail="0 articles dans la base")


# on va chercher les catégories valides pour la suite
def getValidCategories():
    """retourne la liste des catégories auxquelles les articles dans la table arXiv appartiennent"""

    # on récupère tous les articles avec leurs catégories sous forme de liste
    articles = session.query(ArXiv).all()
    # liste des catégories présentes dans les articles
    categories = []

    # parcourir chaque article et ajouter les sous-catégories à un dictionnaire
    for article in articles:
        # Enlever les caractères indésirables avant de diviser les catégories
        categories_str = (
            article.categories.replace("'", "")
            .replace("[", "")
            .replace("]", "")
            .replace(";", "")
            .replace(" ", "")
        )
        # sépare les catégories par des virgules
        catEntry = categories_str.split(",")

        for cat in catEntry:
            if cat not in categories:
                categories.append(cat)
    return categories


@app.get("/categories/")
@manageErrors
def get_categories():
    """
    route qui renvoie le résultat de la fonction getValidCategories,
    ce qui correspond aux catégories auxquelles les artciles dans la base de données sont rattachées
    """
    if len(getValidCategories()) == 0:
        return "il n'y a aucune catégorie disponible. Etes-vous sur d'avoir correctment renseigné les articles?"
    else:
        return getValidCategories()


@app.get("/article/{identifiant}")
@manageErrors
def get_article_by_id(identifiant: str):
    """
    Retourne un article spécifique en fonction de l'ID fourni en tant que paramètre de requête.

    ## Exemple de requête :
    - http://127.0.0.1:8000/article/?id=http://arxiv.org/abs/2501.13107v1
    """
    # print(identifiant)
    try:
        # recherche de l'article
        article = session.query(ArXiv).filter(ArXiv.Id == identifiant).first()
        if not article:
            raise HTTPException(
                status_code=400, detail=f"Aucun article trouvé avec l'ID {identifiant}."
            )
        # mise en forme
        article = formatArticles([article])
        return article
    except HTTPException as he:
        # propager les exceptions HTTP
        raise he


@app.get("/articles/")
@manageErrors
@checkPages
def get_articles(page: int = 1, per_page: int = 10, category: Optional[str] = None):
    """
    Retourne les articles avec pagination :
    - page : numéro de la page (1 par défaut)
    - per_page : nombre d'articles par page (10 par défaut)
    - category : catégorie(s) à filtrer (facultatif, séparées par des virgules)
    En cas de plusieurs catégories, il y aura tous les articles qui appartiennent à au moins une catégorie.
    """

    # verifier catégorie valide
    if category:
        # si plusieurs catégories sont spécifiées, les séparer et les nettoyer
        categories_list = [cat.strip() for cat in category.split(",")]

        # check que toutes les catégories sont valides
        invalid_categories = [
            cat for cat in categories_list if cat not in getValidCategories()
        ]
        if invalid_categories:
            raise HTTPException(
                status_code=400,
                detail=f"category {category} invalid, try one of these : {getValidCategories()}",
            )
        else:
            # filtre sur les catégories spécifiées (ou dans l'une d'elles)
            query = session.query(ArXiv).filter(
                or_(*[ArXiv.categories.like(f"%{cat}%") for cat in categories_list])
            )
    else:
        query = session.query(ArXiv)  # Requête de base

    # pagination
    nbArticles = query.count()
    if nbArticles <= 0:
        # ça ne devrait pas arriver, car la requête est un OU
        raise HTTPException(
            status_code=400,
            detail=f"No articles found for the specified page and filter. nbArticles = : {nbArticles}",
        )
    pageMax = (nbArticles + per_page - 1) // per_page  # Nombre total de pages
    if page > pageMax:
        raise HTTPException(
            status_code=400,
            detail=f"La page demandée est supérieure au nb de pages. Nb de pages : {pageMax}",
        )

    # récupération des articles paginés
    offset = (page - 1) * per_page
    paginatedArticles = query.offset(offset).limit(per_page).all()

    if not paginatedArticles:  # just in case
        raise HTTPException(
            status_code=400,
            detail="No articles found for the specified page and filter.",
        )

    articles_list = formatArticles(paginatedArticles)
    return {
        "total_articles": nbArticles,
        "current_page": page,
        "per_page": per_page,
        "categories": category,
        "total_pages": pageMax,  # Calcul du nombre total de pages
        "articles": articles_list,
    }


@app.get("/count_by_category")
@manageErrors
def count_by_category(page: int = 1, per_page: int = 10):
    """Retourne le nombre d'articles par catégorie"""

    # on récupère tous les articles avec leurs catégories sous forme de liste
    articles = session.query(ArXiv).all()

    # dictionnaire pour stocker le nombre d'articles par catégorie
    # category_count = {}
    category_count: Dict[str, int] = {}

    # parcourir chaque article et ajouter les sous-catégories à un dictionnaire
    for article in articles:
        # Enlever les caractères indésirables avant de diviser les catégories
        # categories_str = article.categories.replace("'", "").replace("[", "").replace("]", "").replace(";", "")
        categories_str = (
            (article.categories or "")
            .replace("'", "")
            .replace("[", "")
            .replace("]", "")
            .replace(";", "")
        )
        # Diviser les catégories par des virgules
        categories = categories_str.split(",")

        # traitement de chaque catégorie
        for category in categories:
            category = category.strip()  # enleve les espaces inutiles
            if category in getValidCategories():  # Vérifier si la catégorie est valide
                if category in category_count:
                    category_count[category] += 1
                else:
                    category_count[category] = 1

    # mise en forme des résultats dans une liste de dictionnaires
    result = [
        {"category": category, "article_count": count}
        for category, count in category_count.items()
    ]

    return {"categories": result}


@app.delete("/deletearticles/{article_id}")
@manageErrors
def delete_article(article_id: str):
    """
    Supprime un article à partir de son ID.
    """
    # vérifier si l'article existe
    existing_article = session.query(ArXiv).filter(ArXiv.Id == article_id).first()
    if not existing_article:
        raise HTTPException(
            status_code=404, detail=f"L'article avec l'ID {article_id} n'existe pas."
        )

    try:
        # supprime l'article de la session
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
        # supprime tous les enregistrements de la table arXiv
        deleted_count = session.query(ArXiv).delete(synchronize_session=False)
        session.commit()
        return {"message": f"{deleted_count} articles supprimés avec succès."}
    except Exception as e:
        session.rollback()
        raise HTTPException(
            status_code=499,
            detail=f"Erreur lors de la suppression de tous les articles : {str(e)}",
        )


@app.put("/updatearticle/{article_id}")
@manageErrors
def update_article(
    article_id: str,
    title: str = Form(...),
    pub_date: str = Form(...),
    update_date: str = Form(...),
    authors: str = Form(...),
    categories: str = Form(...),
    summary: str = Form(...),
):
    """
    Met à jour un article existant à partir de son ID.
    """
    # recherche l'article existant par ID
    existing_article = session.query(ArXiv).filter(ArXiv.Id == article_id).first()
    if not existing_article:
        raise HTTPException(
            status_code=404, detail=f"L'article avec l'ID {article_id} n'existe pas."
        )

    try:
        # mis à jour les champs de l'article
        existing_article.title = title
        existing_article.pub_date = pub_date
        existing_article.update_date = update_date
        existing_article.authors = authors
        existing_article.categories = categories
        existing_article.summary = summary

        # valider la transaction
        session.commit()
        return {"message": f"Article avec l'ID {article_id} mis à jour avec succès."}
    except HTTPException as he:
        session.rollback()
        raise he
