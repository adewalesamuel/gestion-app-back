from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class CompteBancaire(Base):
	__tablename__ = 'compte_bancaires'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	numeroCompte: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	nomBanque: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	codeBanque: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	rib: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)