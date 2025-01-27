from fastapi.testclient import TestClient

from FastAPIapp import app, session
from Modele_Table_ArXiv import ArXiv

client = TestClient(app)
# client.delete("/deleteall/") #nettoyage de la table de test
session.query(ArXiv).delete(synchronize_session=False)  # nettoyage de la table de test

id1 = "ID_test"
data1 = {
    "Id": id1,
    "title": "Titre Test Unique",
    "pub_date": "2025-04-01",
    "update_date": "2025-04-02",
    "authors": "John, Jane",
    "categories": "cs.AI, cs.LG",
    "summary": "Résumé unique de test.",
}

id2 = "ID_test2"
data2 = {
    "Id": id2,
    "title": "Titre 2",
    "pub_date": "2012-04-01",
    "update_date": "2013-04-02",
    "authors": "Monsieur Patate",
    "categories": "cs.CV, cs.LG",
    "summary": "Résumé incroyable...",
}


# ------------------------------------------------------------------------------
# 2. Test de la route GET "/" (root), qui doit retourner "hello world"
# ------------------------------------------------------------------------------
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == "hello world"


# ------------------------------------------------------------------------------
# 3. Test de la route POST "/addarticle/"
# ------------------------------------------------------------------------------
def test_add_article_unique_id():
    response = client.post("/addarticle/", data=data1)
    assert response.status_code == 200
    assert response.json() == {"message": "Article ajouté avec succès"}

    # Vérifier dans la DB
    article_db = session.query(ArXiv).filter_by(Id=id1).first()
    assert article_db is not None
    assert article_db.title == "Titre Test Unique"

    # ajouter à nouveau le même article
    response = client.post("/addarticle/", data=data1)
    assert response.status_code == 400
    assert response.json() == {"detail": f"400: L'article avec l'ID {id1} existe déjà."}


# ------------------------------------------------------------------------------
# 4. Test de la route GET "/articles/all"
# ------------------------------------------------------------------------------
def test_get_articles_all():
    response = client.get("/articles/all")
    assert response.status_code == 200

    data = response.json()
    # on vérifie qu'il y a au moins un article
    assert "articles" in data
    assert data["articles"] is not None
    assert len(data["articles"]) > 0
    # On peut vérifier la présence de l'article qu'on vient d'ajouter
    assert data["articles"][0] is not None
    assert data["articles"][0]["Id"] == id1
    assert data["articles"][0]["Title"] == "Titre Test Unique"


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
    session.query(ArXiv).delete(
        synchronize_session=False
    )  # nettoyage de la table de test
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
    session.query(ArXiv).delete(
        synchronize_session=False
    )  # nettoyage de la table de test
    response = client.get("/categories/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, str)
    assert (
        data
        == "il n'y a aucune catégorie disponible. Etes-vous sur d'avoir correctment renseigné les articles?"
    )


# ------------------------------------------------------------------------------
# 7. Test de la route GET "/article/{identifiant}"
# ------------------------------------------------------------------------------
def test_get_article_by_id():
    """
    On récupère l'article qu'on a ajouté: "http://arxiv.org/abs/test_article"
    """
    # on rajoute un article dans la base
    client.post("/addarticle/", data=data1)
    client.post("/addarticle/", data=data2)

    response = client.get(f"/article/{id1}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data[0], dict)
    assert data[0] is not None
    assert data[0]["Id"] == id1

    response = client.get(f"/article/{id2}")
    assert response.status_code == 200
    data = response.json()
    assert data[0] is not None
    assert data[0]["Id"] == id2


def test_get_article_by_id_not_found():
    response = client.get("/article/Fake_ID")
    assert response.status_code == 400
    assert response.json() == {"detail": "Aucun article trouvé avec l'ID Fake_ID."}


# ------------------------------------------------------------------------------
# 8. Test de la route GET "/articles/" (pagination + filtrage éventuel)
# ------------------------------------------------------------------------------
def test_get_articles():
    # teste la pagination page=1, per_page=1
    response = client.get("/articles/?page=1&per_page=10")
    assert response.status_code == 200
    data = response.json()
    assert "articles" in data
    assert len(data["articles"]) == 2

    # Test avec un filtre de catégorie
    response_cat = client.get("/articles/?page=1&per_page=10&category=cs.AI")
    # Pas d'assertion stricte sur le nombre, car dépend de la DB
    assert response_cat.status_code == 200
    data_cat = response_cat.json()
    assert "articles" in data_cat


def test_get_articles_Exceptions():

    response = client.get("/articles/?category=fake_category")
    assert response.status_code == 400
    assert response.json() == {
        "detail": "category fake_category invalid, try one of these : ['cs.AI', 'cs.LG', 'cs.CV']"
    }

    response = client.get("/articles/?page=100&per_page=10")
    assert response.status_code == 400
    assert response.json() == {
        "detail": "La page demandée est supérieure au nb de pages. Nb de pages : 1"
    }


## DECORATEUR checkpages
def test_decorateur_checkpages():
    response = client.get("/articles/?page=-3&per_page=10")
    assert response.status_code == 422
    assert response.json() == {
        "detail": "Les paramètres 'page' et 'per_page' doivent être supérieurs ou égaux à 1."
    }


# ------------------------------------------------------------------------------
# 9. Test de la route GET "/count_by_category"
# ------------------------------------------------------------------------------
def test_count_by_category():
    response = client.get("/count_by_category")
    assert response.status_code == 200
    data = response.json()
    assert "categories" in data
    assert len(data["categories"]) == 3
    assert (
        ("cs.AI" in data["categories"][0]["category"])
        or ("cs.AI" in data["categories"][1]["category"])
        or ("cs.AI" in data["categories"][2]["category"])
    )
    assert (
        ("cs.CV" in data["categories"][0]["category"])
        or ("cs.CV" in data["categories"][1]["category"])
        or ("cs.CV" in data["categories"][2]["category"])
    )
    assert (
        ("cs.LG" in data["categories"][0]["category"])
        or ("cs.LG" in data["categories"][1]["category"])
        or ("cs.LG" in data["categories"][2]["category"])
    )
    assert (
        data["categories"][0]["article_count"]
        + data["categories"][1]["article_count"]
        + data["categories"][2]["article_count"]
        == 4
    )


# ------------------------------------------------------------------------------
# 10. Test de la route PUT "/updatearticle/{article_id}"
# ------------------------------------------------------------------------------
def test_update_article():
    data = {
        "title": "Titre Mis à Jour",
        "pub_date": "2025-02-01",
        "update_date": "2025-02-02",
        "authors": "John Updated, Jane Updated",
        "categories": "cs.CV",
        "summary": "Résumé mis à jour.",
    }
    response = client.put(f"/updatearticle/{id1}", data=data)
    assert response.status_code == 200
    res_json = response.json()
    assert f"Article avec l'ID {id1} mis à jour avec succès." in res_json["message"]

    # Vérifier en base
    article_db = session.query(ArXiv).filter_by(Id=f"{id1}").first()
    assert article_db.title == "Titre Mis à Jour"
    assert article_db.categories == "cs.CV"


def test_update_article_Exception():
    data = {
        "title": "Titre Mis à Jour",
        "pub_date": "2025-02-01",
        "update_date": "2025-02-02",
        "authors": "John Updated, Jane Updated",
        "categories": "cs.CV",
        "summary": "Résumé mis à jour.",
    }

    response = client.put("/updatearticle/Fake_ID", data=data)
    assert response.status_code == 404
    assert response.json() == {"detail": "L'article avec l'ID Fake_ID n'existe pas."}


# ------------------------------------------------------------------------------
# 11. Test de la route DELETE "/deletearticles/{article_id}"
# ------------------------------------------------------------------------------
def test_delete_article():
    # On va supprimer l'article avec id1
    response = client.delete(f"/deletearticles/{id1}")
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Article avec l'ID {id1} supprimé avec succès."
    }

    # Vérifier en base
    article_db = session.query(ArXiv).filter_by(Id=f"{id1}").first()
    assert article_db is None


def test_delete_article_not_found():
    response = client.delete("/deletearticles/Fake_ID")
    assert response.status_code == 404
    assert response.json() == {"detail": "L'article avec l'ID Fake_ID n'existe pas."}


# ------------------------------------------------------------------------------
# 12. Test de la route DELETE "/deleteall/"
# ------------------------------------------------------------------------------
def test_delete_all_articles():
    response = client.delete("/deleteall/")
    assert response.status_code == 200
    assert response.json() == {"message": "1 articles supprimés avec succès."}

    # Vérifier en base
    count = session.query(ArXiv).count()
    assert count == 0


def test_delete_all_articles_empty():
    response = client.delete("/deleteall/")
    assert response.status_code == 200
    assert response.json() == {"message": "0 articles supprimés avec succès."}
