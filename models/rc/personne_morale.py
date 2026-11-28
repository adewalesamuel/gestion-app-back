from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.rc.enum import PersonEntityType

class PersonneMorale(Base):
	__tablename__ = 'personne_morales'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	classification_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('classifications.id', ondelete='CASCADE'), nullable = False)
	classification = relationship('Classification', back_populates = 'personne_morales')
	type: MappedColumn[str] = mapped_column(Enum(PersonEntityType) , nullable = False)
	nomSociete: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	formeJuridique: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	dateCreation: MappedColumn[date] = mapped_column(Date , nullable = False)
	siegeSocial: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	canalVHF: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	portsActvites: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	capitalSocial: MappedColumn[int] = mapped_column(Integer , nullable = False)
	partIvoirienne: MappedColumn[int] = mapped_column(Integer , nullable = False)
	compteContribuable: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	actifs: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	compteBancaires: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	partenaires: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	investissementPrevisionnels: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	representants: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)