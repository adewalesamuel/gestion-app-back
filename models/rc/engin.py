from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Engin(Base):
	__tablename__ = 'engins'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	classification_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('classifications.id', ondelete='CASCADE'), nullable = False)
	classification = relationship('Classification', back_populates = 'engins')
	proprietaire_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('proprietaires.id', ondelete='CASCADE'), nullable = False)
	proprietaire = relationship('Proprietaire', back_populates = 'engins')
	operateur_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('operateurs.id', ondelete='CASCADE'), nullable = False)
	operateur = relationship('Operateur', back_populates = 'engins')
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	type: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	immatriculation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	dateImmatriculation: MappedColumn[date] = mapped_column(Date , nullable = False)
	pavillon: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	portEnregistrement: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	anneeConstruction: MappedColumn[int] = mapped_column(Integer , nullable = False)
	lieuConstruction: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	materiauxConstruction: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	membreEquipage: MappedColumn[int] = mapped_column(Integer , nullable = False)
	caracteristiques: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	coque: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	propulsion: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	documentsBord: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	equipementsProtectionIncendie: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	navigation: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	hygiene: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)