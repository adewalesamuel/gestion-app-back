from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Contact(Base):
	__tablename__ = 'contacts'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	profile_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('profiles.id', ondelete='CASCADE'), nullable = False)
	profile = relationship('Profile', back_populates = 'contacts')
	company_info_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('company_infos.id', ondelete='CASCADE'), nullable = False)
	company_info = relationship('CompanyInfo', back_populates = 'contacts')
	type: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	valeur: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)