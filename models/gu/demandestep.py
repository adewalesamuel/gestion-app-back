from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base
from ...core.gu.enum import ConditionValidationStatus

class DemandeStep(Base):
	__tablename__ = 'demandesteps'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demande_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('demandes.id', ondelete='CASCADE'), nullable = False)
	demande = relationship('Demande', back_populates = 'demandesteps')
	title: Mapped[str] = mapped_column(String(225) , nullable = False)
	position: Mapped[int] = mapped_column(Integer , nullable = False)
	comment: Mapped[str] = mapped_column(Text , nullable = True)
	active: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	status: Mapped[str] = mapped_column(String(225) , nullable = False)
	endDate: Mapped[date] = mapped_column(Date , nullable = False)
	conditionValidation: Mapped[str] = mapped_column(Enum(ConditionValidationStatus) , nullable = False)
	isOrderRecette: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	isOrderRecettePayment: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)