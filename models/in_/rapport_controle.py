from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class RapportControle(Base):
	__tablename__ = 'rapport_controles'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	controle_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('controles.id', ondelete='CASCADE'), nullable = False)
	controle = relationship('Controle', back_populates = 'rapport_controles')
	utilisateur_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('utilisateurs.id', ondelete='CASCADE'), nullable = False)
	utilisateur = relationship('Utilisateur', back_populates = 'rapport_controles')
	date_rapport: MappedColumn[date] = mapped_column(Date , nullable = False)
	observations: MappedColumn[str] = mapped_column(Text , nullable = False)
	url_document: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)