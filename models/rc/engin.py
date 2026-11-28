from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.rc.enum import EngineType

class Engin(Base):
	__tablename__ = 'engins'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	classification_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('classifications.id', ondelete='CASCADE'), nullable = False)
	classification = relationship('Classification', back_populates = 'engins', foreign_keys=[classification_id])
	proprietaire_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('personnes.id', ondelete='CASCADE'), nullable = False)
	proprietaire = relationship('Personne', back_populates = 'engins_proprietaire', foreign_keys=[proprietaire_id])
	operateur_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('personnes.id', ondelete='CASCADE'), nullable = False)
	operateur = relationship('Personne', back_populates = 'engins_operateur', foreign_keys=[operateur_id])
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	type: MappedColumn[str] = mapped_column(Enum(EngineType) , nullable = False)
	immatriculation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	dateImmatriculation: MappedColumn[date] = mapped_column(Date , nullable = False)
	pavillon: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	portEnregistrement: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	anneeConstruction: MappedColumn[int] = mapped_column(Integer , nullable = False)
	lieuConstruction: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	materiauxConstruction: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	membreEquipage: MappedColumn[int] = mapped_column(Integer , nullable = False)
	caracteristiques: MappedColumn[list] = mapped_column(JSON , nullable = False)
	coque: MappedColumn[list] = mapped_column(JSON , nullable = False)
	propulsion: MappedColumn[list] = mapped_column(JSON , nullable = False)
	documentsBord: MappedColumn[list] = mapped_column(JSON , nullable = False)
	equipementsProtectionIncendie: MappedColumn[list] = mapped_column(JSON , nullable = False)
	navigation: MappedColumn[list] = mapped_column(JSON , nullable = False)
	hygiene: MappedColumn[list] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)