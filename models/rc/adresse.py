from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class Adresse(Base):
	__tablename__ = 'adresses'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	rue: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	numero: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	immeuble: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	etage: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	porte: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	commune: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	quartier: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	ville: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	codePostal: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	pays: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)