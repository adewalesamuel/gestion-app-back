from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.re.enum import ComplaintStatus, ComplaintType, SeverityLevel

class Reclamation(Base):
	__tablename__ = 'reclamations'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	ordre_recette_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('ordre_recettes.id', ondelete='CASCADE'), nullable = False)
	ordre_recette = relationship('OrdreRecette', back_populates = 'reclamations')
	numeroReclamation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	numeroOrdre: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	typeReclamation: MappedColumn[str] = mapped_column(Enum(ComplaintType) , nullable = False)
	criticite: MappedColumn[str] = mapped_column(Enum(SeverityLevel) , nullable = False)
	objet: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	description: MappedColumn[str] = mapped_column(Text , nullable = True)
	statut: MappedColumn[str] = mapped_column(Enum(ComplaintStatus) , nullable = False)
	dateCreation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)