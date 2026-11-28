from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class PaymentTypeField(Base):
	__tablename__ = 'payment_type_fields'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	payment_type_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('payment_types.id', ondelete='CASCADE'), nullable = False)
	payment_type = relationship('PaymentType', back_populates = 'payment_type_fields')
	fieldName: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	fieldLabel: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	fieldType: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	required: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	displayOrder: MappedColumn[int] = mapped_column(Integer , nullable = False)
	placeholder: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	logoUrl: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	deleted: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)