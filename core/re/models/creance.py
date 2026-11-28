from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Creance(Base):
	__tablename__ = 'creances'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	ordre_recette_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('ordre_recettes.id', ondelete='CASCADE'), nullable = False)
	ordre_recette = relationship('OrdreRecette', back_populates = 'creances')
	numeroOrdre: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	typeCreance: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	montantInitial: MappedColumn[int] = mapped_column(Integer , nullable = False)
	montantPaye: MappedColumn[int] = mapped_column(Integer , nullable = False)
	montantRestant: MappedColumn[int] = mapped_column(Integer , nullable = False)
	devise: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	dateEcheance: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	dateCreation: MappedColumn[date] = mapped_column(Date , nullable = False)
	joursDeRetard: MappedColumn[int] = mapped_column(Integer , nullable = False)
	tauxPaiement: MappedColumn[int] = mapped_column(Integer , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)