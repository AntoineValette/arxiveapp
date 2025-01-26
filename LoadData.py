import requests
from ArXivExtract import getFeed, feedToArticles
import re
import argparse

def initialize(nb: int):
    """
    permet de charger des documents dans la base de données arXiv en appelant le endpoint POST de l'app
    à lancer quand l'app est active (uvicorn FastAPIapp:app)
    """
    # URL de ton API FastAPI local
    url = "http://127.0.0.1:8000/addarticle/"

    try:
        articles_a_charger = getFeed(nb)
        #print(articles_a_charger)
        for article in feedToArticles(articles_a_charger):
            # simplifier l'id pour que ce ne soit plus un url
            simple_id = article.Id.split('/')[-1]
            # convertir les auteurs en string
            authors = str([",".join(str(value) for value in author.values()) for author in article.authors])
            # convertir categories en string
            categories = str([(dcat['term']) for dcat in article.categories])
            # traitement sur Title
            title = article.title.replace("\n ", "").replace("\r ", "").replace("\t ",
                                                                                "")  # remplace \n, \t, etc. par des espaces
            # traitement sur  le résumé
            summary = re.sub(r'\\[nrt]', ' ', article.summary)  # remplace \n, \t, etc. par des espaces
            summary = summary.replace("\\", "")  # supprime les barres obliques inverses
            summary = re.sub(r'\s+', ' ', summary)  # remplace plusieurs espaces par un seul


            # Données à envoyer dans la requête
            data = {
                'Id': simple_id,  # Utiliser l'id réel de l'article
                'title': title,  # Utiliser le titre réel
                'pub_date': article.pub_date,  # Assurez-vous que c'est une chaîne de caractères
                'update_date': article.update_date,  # Idem pour la date de mise à jour
                'authors': authors,  # Auteurs comme chaîne
                'categories': categories,  # Catégories comme chaîne
                'summary': summary  # Résumé nettoyé
            }
            #print(data)

            # Effectuer la requête POST
            response = requests.post(url, data=data)

            # Vérifier la réponse
            if response.status_code == 200:
                print(response.json())
            else:
                print(f"Erreur: {response.status_code}, {response.text}")

    except Exception as e:
        print(f"Erreur lors du traitement des articles: {str(e)}")


def nb_in_range(value):
    """Vérifie que la valeur est un entier entre 1 et 199."""
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' n'est pas un entier valide.")
    if not (1 <= ivalue <= 199):
        raise argparse.ArgumentTypeError(f"Le nombre doit être entre 1 et 199 (reçu : {ivalue}).")
    return ivalue


if __name__ == "__main__":
    """
    Permet d'executer initialize directement depuis le terminal
    """
    parser = argparse.ArgumentParser(description="Charge des articles depuis ArXiv.")
    parser.add_argument(
        "nb",
        type=nb_in_range,  # Utilisation de la fonction de validation définie ci-dessus
        help="Nombre d'articles à charger (entre 1 et 199)."
    )

    args = parser.parse_args()

    # Appel de votre fonction d'initialisation avec la valeur validée
    initialize(args.nb)

