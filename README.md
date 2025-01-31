# Projet ArXivApp

ArXivApp est une application FastAPI qui permet de gérer des articles extraits d’ArXiv. 
Elle inclut des endpoints pour ajouter, récupérer, mettre à jour et supprimer des articles dans une base de données SQLite. 
Le projet comprend également des scripts pour initialiser la base de données et charger des articles à partir du flux ArXiv.

![Architecture de ce projet](/other/schema.png?raw=true "Architecture de ce projet")


# Table des matières
[Installation](#installation)

[Lancement de l’application](#lancement-de-l’application)

[Endpoints API](#endpoints-API)

  [Racine](#racine)

  [Récupération des articles](#récupération-des-articles)

  [Gestion des articles](#gestion-des-articles)

[Tests](...)

[Linters](...)
  

# Installation
1.	Cloner le dépôt : https://gitlab-student.centralesupelec.fr/antoine.valette/arxiveapp.git
```bash
git clone https://gitlab-student.centralesupelec.fr/antoine.valette/arxiveapp.git
cd arxiveapp    
```

2.	Créer et activer un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
```

3.	Installer les dépendances :
```bash
pip install -r requirements.txt
```
    
# Lancement de l’application
1.	Depuis le terminal, lancer le serveur FastAPI en mode développement avec auto-reload :
```bash
uvicorn FastAPIapp:app --reload --host 127.0.0.1 --port 8000
```

2. Depuis une deuxième fenêtre de terminal, depuis le même dossier, charger des données dans la base : 
```bash
python loadData2.py 10 #charge 10 documents les plus récents de ArXiv
```

# Endpoints API

## Racine
### GET /
Retourne un simple message “hello world”.

Pour tester : 
```bash
curl -X GET http://127.0.0.1:8000
```
```url
http://127.0.0.1:8000/
```

## Récupération des articles

**CONSEIL : pour visualiser les requêtes GET, télécharger une extension JSON Viewer sur le navigateur**

### GET /articles/all
Retourne tous les articles sans pagination.

Pour tester: 
```bash
curl -X GET http://127.0.0.1:8000/articles/all | python -m json.tool
```
```url
http://127.0.0.1:8000/articles/all 
```

### GET /article/{identifiant}
Retourne un article spécifique en fonction de l'ID fourni en tant que paramètre de requête.

Pour tester:
```bash
curl -X GET http://127.0.0.1:8000/article/mon_ID_à_rechercher | python -m json.tool # remplacer mon_ID_à_rechercher par un ID dans la table
```
```url
http://127.0.0.1:8000/article/identifiant # remplacer identifiant par un ID dans la table
```

### GET /count_articles
Retourne le nombre total d’articles dans la base de données.

Pour tester: 
```bash
curl -X GET http://127.0.0.1:8000/count_articles
```
```url
http://127.0.0.1:8000/count_articles
```

### GET /categories/
Retourne la liste des catégories valides des articles existants.

Pour tester: 
```bash
curl -X GET http://127.0.0.1:8000/categories/ | python -m json.tool
```
```url
http://127.0.0.1:8000/categories/
```

### GET /articles/
Retourne les articles avec pagination et option de filtrage par catégorie.
Paramètres query :
	•	page (par défaut 1)
	•	per_page (par défaut 10)
	•	category (optionnel, une ou plusieurs catégories séparées par des virgules)
En cas de plusieurs catégories, il y aura tous les articles qui appartiennent à au moins une catégorie. 

Pour tester: 
```bash
curl -X GET http://127.0.0.1:8000/articles/ | python -m json.tool
```
```bash
curl -X GET "http://127.0.0.1:8000/articles/?page=1&per_page=10&category=cs.AI,cs.LG" | python -m json.tool # ATTENTION aux " "
```
```url
http://127.0.0.1:8000/articles/
```
```url
http://127.0.0.1:8000/articles/?page=5&per_page=10&category=cs.AI,cs.LG
```

### GET /count_by_category
Retourne le nombre d’articles par catégorie.

Pour tester: 
```bash
curl -X GET http://127.0.0.1:8000/count_by_category | python -m json.tool
```
```url
http://127.0.0.1:8000/count_by_category
```

## Gestion des articles

### POST /addarticle/
Ajoute un nouvel article.
Les champs sont attendus en tant que données de formulaire :
	•	Id
	•	Title
	•	Publication_Date
	•	Update_Date
	•	Authors
	•	Categories
	•	Summary

Pour tester: 
```bash
curl -X POST http://127.0.0.1:8000/addarticle/ \
-H "Content-Type: application/x-www-form-urlencoded" \
-d "Id=mon_ID_test" \
-d "title=High-Quality Diffusion Models" \
-d "pub_date=2025-01-22" \
-d "update_date=2025-01-23" \
-d "authors=John Doe, Jane Smith" \
-d "categories=cs.AI, cs.CV" \
-d "summary=This is a summary of the article."
```

### PUT /updatearticle/{article_id}
Met à jour un article existant identifié par article_id.
Attends les mêmes champs que pour l’ajout en tant que formulaire.

Pour tester: 
```bash
curl -X PUT "http://127.0.0.1:8000/updatearticle/mon_ID_test" \
-F "title=Nouvel Titre de l'Article" \
-F "pub_date=2025-01-01" \
-F "update_date=2025-01-02" \
-F "authors=Alice Dupont, Bob Martin" \
-F "categories=cs.AI, cs.CV" \
-F "summary=Ceci est le résumé mis à jour de l'article."
```

### DELETE /deletearticles/{article_id}
Supprime un article spécifique à partir de son article_id.

Pour tester: 
```bash
curl -X DELETE http://127.0.0.1:8000/deletearticles/article_id # remplacer article_id par un ID dans la table
```

### DELETE /deleteall/
Supprime tous les articles de la base de données.

Pour tester: 
```bash
curl -X DELETE http://127.0.0.1:8000/deleteall/
```

# Tests

## pytest
Pytest est un framework de test en Python qui permet d’écrire des tests. 
Les différents tests sont situés dans le dossier tests/

```bash
pytest -cov .
```

## mypy
But : 
	- vérifier l’intégrité des annotations de types dans le code, 
	- assurer que les types des variables, fonctions, et classes sont utilisés correctement
	- détecter les incompatibilités de types.

```bash
mypy --config-file other/mypy.ini .
```

# Linters 
But : 
	- détecter d’importations inutilisées.
	- vérifier de la longueur des lignes.
	- assurer de la cohérence des noms de variables.
	- identifier de syntaxes incorrectes ou de constructions de code non optimales.

## ruff
```bash
ruff check .
```

## pylint
```bash
pylint .
```

## other
J'ai aussi utiliser black et isort. 
```bash
black .  
```
```bash
isort .  
```

# Auto-critique
Un point d'amélioration réside dans la taille (nb de lignes) de FastAPIapp.py
Je n'arrivais pas à faire fonctionner mon app après avoir essayé une répartition des endpoints dans plusieurs fichiers.
Cet échec m'aura au moins permis d'utiliser des nouvelles fonctionalités de git pour rétablir mon travail.

On peut faire la même remarque pour test_FastAPIapp.py

Le choix de stocker tout sous forme de string est aussi questionnable. 
Etant donné que je ne fais que de l'affichage, cela se justifie. 


