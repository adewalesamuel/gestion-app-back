from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base
from ...core.gu.enum import ValidatorStepStatus

class ValidatorStep(Base):
	__tablename__ = 'validatorsteps'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demandestep_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('demandesteps.id', ondelete='CASCADE'), nullable = False)
	demandestep = relationship('DemandeStep', back_populates = 'validatorsteps')
	profile: Mapped[str] = mapped_column(String(225) , nullable = False)
	status: Mapped[str] = mapped_column(Enum(ValidatorStepStatus) , nullable = False)
	comment: Mapped[str] = mapped_column(Text , nullable = True)
	validation: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)