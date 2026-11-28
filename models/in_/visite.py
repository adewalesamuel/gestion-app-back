from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import VisitStatus

class Visite(Base):
	__tablename__ = 'visites'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demande_visite_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demande_visites.id', ondelete='CASCADE'), nullable = False)
	demande_visite = relationship('DemandeVisite', back_populates = 'visites')
	navire_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('navires.id', ondelete='CASCADE'), nullable = False)
	navire = relationship('Navire', back_populates = 'visites')
	date_visite: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum(VisitStatus) , nullable = False)
	motif: MappedColumn[str] = mapped_column(Text , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)