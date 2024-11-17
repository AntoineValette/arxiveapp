import ArXivExtract
from Modele_Table_ArXiv import arXiv, Base
from datetime import datetime
from time import mktime
import os
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

#Supprimez le fichier de base de données s'il existe déjà
if os.path.exists("AI.db"):
    os.remove("AI.db")

# Connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)

#création de la base (si elle n'existe pas)
Base.metadata.create_all(engine)

# Créer une session
Session = sessionmaker(bind=engine)
session = Session()

#création de la base
Base.metadata.create_all(engine)

#ajout des infos à la base git
for doc in ArXivExtract.arxivExtract():
    authors = str([",".join(str(value) for value in author.values()) for author in doc["authors"]])
    categories=str([(dcat['term']) for dcat in doc["tags"]])
    document = arXiv(Id=doc["id"],
                     Title=doc["title"],
                     Publication_Date=doc["published"],
                     Publication_Date_Date = datetime.fromtimestamp(mktime(doc["published_parsed"])),
                     Update_Date=doc["updated"],
                     Update_Date_Date=datetime.fromtimestamp(mktime(doc["updated_parsed"])),
                     Authors=authors,
                     Categories=categories,
                     Summary=doc['summary']
                     )
                    # Primary_Category = doc["category"],

    session.add(document)

session.commit()


