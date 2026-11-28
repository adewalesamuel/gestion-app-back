from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import NonConformitySeverity, NonConformityStatus

class NonConformite(Base):
	__tablename__ = 'non_conformites'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	rapport_visite_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('rapport_visites.id', ondelete='CASCADE'), nullable = False)
	rapport_visite = relationship('RapportVisite', back_populates = 'non_conformites')
	description: MappedColumn[str] = mapped_column(Text , nullable = True)
	gravite: MappedColumn[str] = mapped_column(Enum(NonConformitySeverity) , nullable = False)
	mesure_corretive: MappedColumn[str] = mapped_column(Text , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum(NonConformityStatus) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)