from fastapi import FastAPI
from fastapi.responses import JSONResponse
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

#création d'un décorateur pour gérer les execptions
import functools
def bddDown(f):
    @functools.wraps(f)
    def function(*args, **kwargs):  # Ajout de *args et **kwargs
        try:
            return f(*args, **kwargs)
        except ValueError:
            return {"error": "PROBLEME"}
    return function

@app.get("/")
@bddDown
def root():
    """Retourne Hello World"""
    if random.randint(0,100)>50 : #aléatoirement on génère une erreur pour simuler le fait que la BDD soit down
        raise ValueError('db cassée')
    return 'hello world'

@app.get("/articles")
@bddDown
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
@bddDown
def count_articles():
    """Retourne le nombre d'articles dans la base de données"""
    return {"count": session.query(arXiv).count()}
