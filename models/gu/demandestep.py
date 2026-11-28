from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class DemandeStep(Base):
	__tablename__ = 'demandesteps'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demande_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demandes.id', ondelete='CASCADE'), nullable = False)
	demande = relationship('Demande', back_populates = 'demandesteps')
	title: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	position: MappedColumn[int] = mapped_column(Integer , nullable = False)
	comment: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	active: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	status: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	endDate: MappedColumn[date] = mapped_column(Date , nullable = False)
	conditionValidation: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	isOrderRecette: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	isOrderRecettePayment: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)