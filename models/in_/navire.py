from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import VesselType

class Navire(Base):
	__tablename__ = 'navires'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	client_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('clients.id', ondelete='CASCADE'), nullable = False)
	client = relationship('Client', back_populates = 'navires')
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	pavilion: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	type: MappedColumn[str] = mapped_column(Enum(VesselType) , nullable = False)
	imo: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)