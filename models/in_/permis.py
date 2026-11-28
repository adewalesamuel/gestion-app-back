from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import PermitStatus, PermitType

class Permis(Base):
	__tablename__ = 'permiss'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	dossier_permis_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('dossier_permiss.id', ondelete='CASCADE'), nullable = False)
	dossier_permis = relationship('DossierPermis', back_populates = 'permiss')
	examen_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('examens.id', ondelete='CASCADE'), nullable = False)
	examen = relationship('Examen', back_populates = 'permiss')
	type: MappedColumn[str] = mapped_column(Enum(PermitType), nullable = False)
	date_delivrance: MappedColumn[date] = mapped_column(Date , nullable = False)
	date_expiration: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum(PermitStatus), nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)