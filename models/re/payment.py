from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.re.enum import PaymentMethod, PaymentSourceType, SettlementStatus

class Payment(Base):
	__tablename__ = 'payments'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	referenceId: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	amount: MappedColumn[int] = mapped_column(Integer , nullable = False)
	sourceType: MappedColumn[str] = mapped_column(Enum(PaymentSourceType) , nullable = False)
	paymentMethod: MappedColumn[str] = mapped_column(Enum(PaymentMethod) , nullable = False)
	comment: MappedColumn[str] = mapped_column(Text , nullable = False)
	extraFields: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	status: MappedColumn[str] = mapped_column(Enum(SettlementStatus) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)