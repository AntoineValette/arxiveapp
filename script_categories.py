from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from Modele_Table_ArXiv import arXiv
import ast

db_url = 'sqlite:///AI.db'  # Remplace par le bon chemin ou URL pour ta base de données

#connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()

'''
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
'''

if __name__ == "__main__":
    print("hello")
    print(session.query(arXiv).all())
    #print(getValidCategories())

