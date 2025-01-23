from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

#classe de base sur laquelle on fait hériter les tables
Base = declarative_base()

#configuration de la table à créer
class arXiv(Base):
    __tablename__ = 'arXiv'
    Id = Column(String, primary_key=True)
    title = Column(String)
    pub_date= Column(String)
    update_date= Column(String)
    authors = Column(String)
    categories= Column(String)
    summary = Column(String)
