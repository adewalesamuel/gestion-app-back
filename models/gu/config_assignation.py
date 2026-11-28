from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class ConfigAssignation(Base):
	__tablename__ = 'config_assignations'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	step_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('steps.id', ondelete='CASCADE'), nullable = False)
	step = relationship('Step', back_populates = 'config_assignations')
	profile_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('profiles.id', ondelete='CASCADE'), nullable = False)
	profile = relationship('Profile', back_populates = 'config_assignations')
	required: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)