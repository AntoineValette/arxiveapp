# Projet ArXivApp

ArXivApp est une application FastAPI qui permet de gérer des articles extraits d’ArXiv. Elle inclut des endpoints pour ajouter, récupérer, mettre à jour et supprimer des articles dans une base de données SQLite. Le projet comprend également des scripts pour initialiser la base de données et charger des articles à partir du flux ArXiv.

![Architecture de ce projet](/Sch%C3%A9ma_arXiv_app.drawio.png?raw=true "Architecture de ce projet")


# Table des matières
[Installation](#installation)

[Lancement de l’application](#lancement-de-l’application)

[Endpoints API](#endpoints-API)

  [Racine](#racine)

  [Gestion des articles](#gestion-des-articles)

  [Récupération des articles](#récupération-des-articles)
  

# Installation
1.	Clone le dépôt :
```bash
git clone <URL_DU_REPO>
cd nom_du_projet    
```
2.	Crée et active un environnement virtuel :
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
```
3.	Installe les dépendances :
```bash
pip install -r requirements.txt
```
    
# Lancement de l’application
1.	Depuis la terminal, lancer le serveur FastAPI en mode développement avec auto-reload :
```bash
uvicorn FastAPIapp:app --reload --host 127.0.0.1 --port 8000
```
2. Depuis une deuxième fenêtre de terminal, charger des données dans la base : 
```bash
python loadData2.py 100 #charge 100 documents les plus récents de ArXiv
```

# Endpoints API

## Racine
GET /
Retourne un simple message “hello world”.

Pour tester : 
```bash
curl -X GET http://127.0.0.1:8000/articles/all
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
     -d "Id=http://arxiv.org/abs/1234.56789v1" \
     -d "Title=Test Article" \
     -d "Publication_Date=2025-01-01" \
     -d "Update_Date=2025-01-02" \
     -d "Authors=['Author One', 'Author Two']" \
     -d "Categories=['cs.AI', 'cs.LG']" \
     -d "Summary=This is a test article summary."
```

### PUT /updatearticle/{article_id}
Met à jour un article existant identifié par article_id.
Attends les mêmes champs que pour l’ajout en tant que formulaire.

Pour tester: 
```bash
	curl
```

### DELETE /deletearticles/{article_id}
Supprime un article spécifique à partir de son article_id.

Pour tester: 
```bash
	curl
```

### DELETE /deleteall/
Supprime tous les articles de la base de données.

Pour tester: 
```bash
	curl
```

## Récupération des articles

### GET /articles/all
Retourne tous les articles sans pagination.

Pour tester: 
```bash
	curl
```

### GET /count_articles
Retourne le nombre total d’articles dans la base de données.

Pour tester: 
```bash
	curl
```

### GET /categories/
Retourne la liste des catégories valides des articles existants.

Pour tester: 
```bash
	curl
```

### GET /articles/
Retourne les articles avec pagination et option de filtrage par catégorie.
Paramètres query :
	•	page (par défaut 1)
	•	per_page (par défaut 10)
	•	category (optionnel, une ou plusieurs catégories séparées par des virgules)

Pour tester: 
```bash
	curl
```

### GET /articles/{category}
Retourne les articles pour une ou plusieurs catégories spécifiques avec pagination.
Paramètres d’URL :
	•	{category} : une ou plusieurs catégories séparées par une virgule
Query parameters :
	•	page (par défaut 1)
	•	per_page (par défaut 10)

Pour tester: 
```bash
	curl
```

### GET /count_by_category
Retourne le nombre d’articles par catégorie.

Pour tester: 
```bash
	curl
```
