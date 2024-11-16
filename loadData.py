import ArXivExtract

from datetime import datetime
from time import mktime

import os

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

from fastapi import FastAPI
from fastapi.responses import JSONResponse

#création app
app = FastAPI()

#Supprimez le fichier de base de données s'il existe déjà
if os.path.exists("AI.db"):
   os.remove("AI.db")

# Connexion à la base de données SQLite
engine = create_engine('sqlite:///AI.db', echo=True)

# Créer une session
Session = sessionmaker(bind=engine)
session = Session()


#classe de base sur laquelle on fait hériter les tables
Base = declarative_base()

#configuration de la table à créer
class arXiv(Base):
    __tablename__ = 'arXiv'
    Id = Column(String, primary_key=True)
    Title = Column(String)
    Publication_Date= Column(String)
    Publication_Date_Date= Column(DateTime)
    Update_Date = Column(String)
    Update_Date_Date= Column(DateTime)
    Authors = Column(String)
    Categories= Column(String)
    Summary = Column(String)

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


