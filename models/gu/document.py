from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Document(Base):
	__tablename__ = 'documents'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demandestep_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demandesteps.id', ondelete='CASCADE'), nullable = False)
	demandestep = relationship('Demandestep', back_populates = 'documents')
	name: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	code: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	description: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	actor: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	file: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	extention: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	required: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	applicable: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	nonApplicable: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)