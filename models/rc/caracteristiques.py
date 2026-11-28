from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class Caracteristiques(Base):
	__tablename__ = 'caracteristiquess'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	longueurHorstTout: MappedColumn[int] = mapped_column(Integer , nullable = False)
	largeurHorsTout: MappedColumn[int] = mapped_column(Integer , nullable = False)
	tirantEau: MappedColumn[int] = mapped_column(Integer , nullable = False)
	tonnageBrut: MappedColumn[int] = mapped_column(Integer , nullable = False)
	tonnageNet: MappedColumn[int] = mapped_column(Integer , nullable = False)
	puissanceMoteur: MappedColumn[int] = mapped_column(Integer , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)