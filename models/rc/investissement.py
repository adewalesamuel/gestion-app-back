from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Investissement(Base):
	__tablename__ = 'investissements'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	typeInvestissement: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	montantPrevu: MappedColumn[int] = mapped_column(Integer , nullable = False)
	datePrevisionnelle: MappedColumn[date] = mapped_column(Date , nullable = False)
	description: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	annee: MappedColumn[int] = mapped_column(Integer , nullable = False)
	montantPrevisionnel: MappedColumn[int] = mapped_column(Integer , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)