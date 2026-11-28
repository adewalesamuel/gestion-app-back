from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.in_.enum import ClientType

class Client(Base):
	__tablename__ = 'clients'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	type: MappedColumn[str] = mapped_column(Enum(ClientType) , nullable = False)
	email: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	telephone: MappedColumn[str] = mapped_column(String(225) ,unique = True, nullable = False)
	numero_agrement: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	adresse: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)