"""
Modele_Table_ArXiv Module
===================

Ce module stocke le modèle de la table ArXiv
"""

from typing import Optional

from sqlalchemy import Column, String
from sqlalchemy.orm import DeclarativeMeta, declarative_base

# Classe de base sur laquelle on fait hériter les tables
Base: DeclarativeMeta = declarative_base()


# Configuration de la table à créer
class ArXiv(Base):
    __tablename__ = "ArXiv"
    Id: str = Column(String, primary_key=True, index=True)
    title: Optional[str] = Column(String, nullable=True)
    pub_date: Optional[str] = Column(String, nullable=True)
    update_date: Optional[str] = Column(String, nullable=True)
    authors: Optional[str] = Column(String, nullable=True)
    categories: Optional[str] = Column(String, nullable=True)
    summary: Optional[str] = Column(String, nullable=True)
