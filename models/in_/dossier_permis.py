from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import PermitStatus

class DossierPermis(Base):
	__tablename__ = 'dossier_permiss'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demande_permis_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demande_permiss.id', ondelete='CASCADE'), nullable = False)
	demande_permis = relationship('DemandePermis', back_populates = 'dossier_permiss')
	eleve_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('eleves.id', ondelete='CASCADE'), nullable = False)
	eleve = relationship('Eleve', back_populates = 'dossier_permiss')
	statut: MappedColumn[str] = mapped_column(Enum(PermitStatus) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)