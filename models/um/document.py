from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.um.enum import DocumentType

class UM_Document(Base):
	__tablename__ = 'um_documents'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	profile_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('um_profiles.id', ondelete='CASCADE'), nullable = False)
	profile = relationship('UM_Profile', back_populates = 'documents')
	type: MappedColumn[str] = mapped_column(Enum(DocumentType) , nullable = False)
	number: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	expired_at: MappedColumn[date] = mapped_column(Date , nullable = False)
	doc_link: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)