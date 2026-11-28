from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class PaymentType(Base):
	__tablename__ = 'payment_types'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	code: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	label: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	description: MappedColumn[str] = mapped_column(Text , nullable = True)
	logoUrl: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	active: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	displayOrder: MappedColumn[int] = mapped_column(Integer , nullable = False)
	deleted: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)