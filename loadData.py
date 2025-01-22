import requests
import ArXivExtract
import re
import argparse
import os
import subprocess

#if os.path.exists("AI.db"):
    #os.remove("AI.db")
    #print("Database already exists")

def initialize(nb: int):
    # URL de ton API FastAPI local
    url = "http://127.0.0.1:8000/addarticle/"

    try:
        articles_a_charger = ArXivExtract.getFeed(nb)
        for article in ArXivExtract.feedToArticles(articles_a_charger):
            # simplifier l'id pour que ce ne soit plus un url
            simple_id = article.id.split('/')[-1]
            # convertir les auteurs en string
            authors = str([",".join(str(value) for value in author.values()) for author in article.authors])
            # convertir categories en string
            categories = str([(dcat['term']) for dcat in article.secondary_cat])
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
                'Title': title,  # Utiliser le titre réel
                'Publication_Date': article.pub_date,  # Assurez-vous que c'est une chaîne de caractères
                'Update_Date': article.update_date,  # Idem pour la date de mise à jour
                'Authors': authors,  # Auteurs comme chaîne
                'Categories': categories,  # Catégories comme chaîne
                'Summary': summary  # Résumé nettoyé
            }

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
    """Fonction de validation pour s'assurer que 'value' est un entier entre 1 et 200."""
    try:
        ivalue = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' n'est pas un entier valide.")

    if not (1 <= ivalue <= 200):
        raise argparse.ArgumentTypeError(f"La valeur doit être entre 1 et 200 (reçu : {ivalue}).")
    return ivalue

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
    import argparse  # Assurez-vous d'importer argparse
    # Définition de nb_in_range ici ou dans un autre module importé

    parser = argparse.ArgumentParser(description="Charge des articles depuis ArXiv.")
    parser.add_argument(
        "nb",
        type=nb_in_range,  # Utilisation de la fonction de validation définie ci-dessus
        help="Nombre d'articles à charger (entre 1 et 199)."
    )

    args = parser.parse_args()

    # Appel de votre fonction d'initialisation avec la valeur validée
    initialize(args.nb) 

    # Appel de ta fonction d'initialisation avec la valeur validée
    initialize(args.nb)
