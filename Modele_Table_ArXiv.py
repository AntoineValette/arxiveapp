"""
from sqlalchemy import Column, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.ext.declarative import DeclarativeMeta

#classe de base sur laquelle on fait hériter les tables
Base: DeclarativeMeta = declarative_base()

#configuration de la table à créer
class arXiv(Base):
    __tablename__ = 'arXiv'
    Id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=True)
    pub_date= Column(String, nullable=True)
    update_date= Column(String, nullable=True)
    authors = Column(String, nullable=True)
    categories= Column(String, nullable=True)
    summary = Column(String, nullable=True)
"""

from sqlalchemy import Column, String
from sqlalchemy.orm import declarative_base, DeclarativeMeta
from typing import Optional

# Classe de base sur laquelle on fait hériter les tables
Base: DeclarativeMeta = declarative_base()

# Configuration de la table à créer
class ArXiv(Base):
    __tablename__ = 'ArXiv'
    Id: str = Column(String, primary_key=True, index=True)
    title: Optional[str] = Column(String, nullable=True)
    pub_date: Optional[str] = Column(String, nullable=True)
    update_date: Optional[str] = Column(String, nullable=True)
    authors: Optional[str] = Column(String, nullable=True)
    categories: Optional[str] = Column(String, nullable=True)
    summary: Optional[str] = Column(String, nullable=True)
