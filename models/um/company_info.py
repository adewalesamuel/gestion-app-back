from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class CompanyInfo(Base):
	__tablename__ = 'company_infos'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	account_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('accounts.id', ondelete='CASCADE'), nullable = False)
	account = relationship('Account', back_populates = 'company_infos')
	name: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	email: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	city: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	town: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	street: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	building: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	floor: MappedColumn[int] = mapped_column(Integer , nullable = False)
	door: MappedColumn[int] = mapped_column(Integer , nullable = False)
	district: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)