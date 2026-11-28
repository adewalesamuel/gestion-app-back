from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import ControlStatus

class Controle(Base):
	__tablename__ = 'controles'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	navire_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('navires.id', ondelete='CASCADE'), nullable = False)
	navire = relationship('Navire', back_populates = 'controles')
	date_controle: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum(ControlStatus) , nullable = False)
	motif: MappedColumn[str] = mapped_column(Text , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)