from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.rc.enum import PersonEntityType, BloodType, DocumentNature

class PersonnePhysique(Base):
	__tablename__ = 'personne_physiques'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	classification_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('classifications.id', ondelete='CASCADE'), nullable = False)
	classification = relationship('Classification', back_populates = 'personne_physiques')
	type: MappedColumn[str] = mapped_column(Enum(PersonEntityType) , nullable = False)
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	prenoms: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	dateNaissance: MappedColumn[date] = mapped_column(Date , nullable = False)
	lieuNaissance: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	nationalite: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	filiation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	numeroDocument: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	natureDocument: MappedColumn[str] = mapped_column(Enum(DocumentNature) , nullable = False)
	groupeSanguin: MappedColumn[str] = mapped_column(Enum(BloodType) , nullable = False)
	visage: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	yeux: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	taille: MappedColumn[int] = mapped_column(Integer , nullable = False)
	poids: MappedColumn[int] = mapped_column(Integer , nullable = False)
	signesParticuliers: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	contacts: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	adresse: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)