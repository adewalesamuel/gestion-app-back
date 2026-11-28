from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class RapportExamen(Base):
	__tablename__ = 'rapport_examens'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	examen_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('examens.id', ondelete='CASCADE'), nullable = False)
	examen = relationship('Examen', back_populates = 'rapport_examens')
	utilisateur_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('utilisateurs.id', ondelete='CASCADE'), nullable = False)
	utilisateur = relationship('Utilisateur', back_populates = 'rapport_examens')
	date_rapport: MappedColumn[date] = mapped_column(Date , nullable = False)
	url_document: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)