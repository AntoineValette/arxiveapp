from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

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