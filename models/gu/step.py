from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Step(Base):
	__tablename__ = 'steps'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	name: Mapped[str] = mapped_column(String(225) , nullable = False)
	position: Mapped[int] = mapped_column(Integer , nullable = False)
	step_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('steps.id', ondelete='CASCADE'), nullable = False)
	step = relationship('Step', back_populates = 'steps', remote_side=[id])
	workflow_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('workflows.id', ondelete='CASCADE'), nullable = False)
	workflow = relationship('Workflow', back_populates = 'steps')
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)