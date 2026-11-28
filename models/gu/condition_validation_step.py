from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class ConditionValidationStep(Base):
	__tablename__ = 'condition_validation_steps'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	step_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('steps.id', ondelete='CASCADE'), nullable = False)
	step = relationship('Step', back_populates = 'condition_validation_steps')
	condition_validation_step_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('condition_validation_steps.id', ondelete='CASCADE'), nullable = False)
	condition_validation_step = relationship('ConditionValidationStep', back_populates = 'condition_validation_steps')
	name: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	conditionvalidation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)