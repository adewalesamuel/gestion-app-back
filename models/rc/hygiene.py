from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class Hygiene(Base):
	__tablename__ = 'hygienes'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	nombreToilettes: MappedColumn[int] = mapped_column(Integer , nullable = False)
	systemeEauPotable: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	capaciteReservoirEau: MappedColumn[int] = mapped_column(Integer , nullable = False)
	systemeEauxUsees: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	systemeVentilation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)