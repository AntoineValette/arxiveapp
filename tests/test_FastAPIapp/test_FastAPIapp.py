import pytest
from fastapi.testclient import TestClient
from FastAPIapp import app, session
from Modele_Table_ArXiv import arXiv
import uuid

from tests.conftest import valid_article

client = TestClient(app)
#client.delete("/deleteall/") #nettoyage de la table de test
session.query(arXiv).delete(synchronize_session=False) # nettoyage de la table de test

# ------------------------------------------------------------------------------
# 2. Test de la route GET "/" (root), qui doit retourner "hello world"
# ------------------------------------------------------------------------------
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == "hello world"

id1 = "ID_test"
data1 = {
        "Id": id1,
        "title": "Titre Test Unique",
        "pub_date": "2025-04-01",
        "update_date": "2025-04-02",
        "authors": "John, Jane",
        "categories": "cs.AI, cs.LG",
        "summary": "Résumé unique de test."
    }

# ------------------------------------------------------------------------------
# 3. Test de la route POST "/addarticle/"
# ------------------------------------------------------------------------------
def test_add_article_unique_id():
    response = client.post("/addarticle/", data=data1)
    assert response.status_code == 200
    assert response.json() == {"message": "Article ajouté avec succès"}

    # Vérifier dans la DB
    article_db = session.query(arXiv).filter_by(Id=id1).first()
    assert article_db is not None
    assert article_db.title == "Titre Test Unique"

    # ajouter à nouveau le même article
    response = client.post("/addarticle/", data=data1)
    assert response.status_code == 400
    assert response.json() == {'detail': f"400: L'article avec l'ID {id1} existe déjà."}


# ------------------------------------------------------------------------------
# 4. Test de la route GET "/articles/all"
# ------------------------------------------------------------------------------
def test_get_articles_all():
    response = client.get("/articles/all")
    assert response.status_code == 200

    data = response.json()
    # on vérifie qu'il y a au moins un article
    assert 'articles' in data
    assert data['articles'] is not None
    assert len(data['articles']) > 0
    # On peut vérifier la présence de l'article qu'on vient d'ajouter
    assert data['articles'][0] is not None
    assert data['articles'][0]['Id'] == id1
    assert data['articles'][0]['Title'] == "Titre Test Unique"

# ------------------------------------------------------------------------------
# 5. Test de la route GET "/count_articles"
# ------------------------------------------------------------------------------
def test_count_articles():
    response = client.get("/count_articles")
    assert response.status_code == 200

    data = response.json()
    assert "nb articles extraits de arXiv" in data
    # On s'assure que c’est un entier et qu’il y ait au moins 1
    assert isinstance(data["nb articles extraits de arXiv"], int)
    assert data["nb articles extraits de arXiv"] == 1

def test_count_articles_empty():
    session.query(arXiv).delete(synchronize_session=False) # nettoyage de la table de test
    response2 = client.get("/count_articles")
    data = response2.json()
    assert response2.status_code == 200
    assert isinstance(data["nb articles extraits de arXiv"], int)
    assert data["nb articles extraits de arXiv"] == 0

# ------------------------------------------------------------------------------
# 6. Test de la route GET "/categories/"
# ------------------------------------------------------------------------------
def test_get_categories():
    # on rajoute un article dans la base
    client.post("/addarticle/", data=data1)

    response = client.get("/categories/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "cs.AI" in data
    assert "cs.LG" in data

def test_get_categories_not_found():
    session.query(arXiv).delete(synchronize_session=False)  # nettoyage de la table de test
    response = client.get("/categories/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, str)
    assert data== "il n'y a aucune catégorie disponible. Etes-vous sur d'avoir correctment renseigné les articles?"


# ------------------------------------------------------------------------------
# 7. Test de la route GET "/article/{identifiant}"
# ------------------------------------------------------------------------------
def test_get_article_by_id():
    """
    On récupère l'article qu'on a ajouté: "http://arxiv.org/abs/test_article"
    """
    # on rajoute un article dans la base
    client.post("/addarticle/", data=data1)

    response = client.get("/article/ID_test")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data[0], dict)
    assert data[0] is not None
    assert data[0]['Id'] == id1

def test_get_article_by_id_not_found():
    response = client.get("/article/Fake_ID")
    assert response.status_code == 400
    assert response.json() == {'detail': "Aucun article trouvé avec l'ID Fake_ID."}

