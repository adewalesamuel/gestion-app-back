from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class AffectationControle(Base):
	__tablename__ = 'affectation_controles'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	controle_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('controles.id', ondelete='CASCADE'), nullable = False)
	controle = relationship('Controle', back_populates = 'affectation_controles')
	utilisateur_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('utilisateurs.id', ondelete='CASCADE'), nullable = False)
	utilisateur = relationship('Utilisateur', back_populates = 'affectation_controles')
	role: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)