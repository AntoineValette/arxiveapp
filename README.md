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















## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
