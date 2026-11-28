from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class MasseSalariale(Base):
	__tablename__ = 'masse_salariales'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	annee: MappedColumn[int] = mapped_column(Integer , nullable = False)
	administratif: MappedColumn[int] = mapped_column(Integer , nullable = False)
	technique: MappedColumn[int] = mapped_column(Integer , nullable = False)
	autres: MappedColumn[int] = mapped_column(Integer , nullable = False)
	total: MappedColumn[int] = mapped_column(Integer , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)