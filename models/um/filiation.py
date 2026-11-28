from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Filiation(Base):
	__tablename__ = 'filiations'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	profile_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('profiles.id', ondelete='CASCADE'), nullable = False)
	profile = relationship('Profile', back_populates = 'filiations')
	fullname: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	parent: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)