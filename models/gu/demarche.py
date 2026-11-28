from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Demarche(Base):
	__tablename__ = 'demarches'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	family_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('familys.id', ondelete='CASCADE'), nullable = False)
	family = relationship('Family', back_populates = 'demarches')
	parentDemarche_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('parentDemarches.id', ondelete='CASCADE'), nullable = False)
	parentDemarche = relationship('ParentDemarche', back_populates = 'demarches')
	code: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	title: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	price: MappedColumn[int] = mapped_column(Integer , nullable = False)
	description: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	fileform: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)