from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.gu.enum import WorkflowType

class Workflow(Base):
	__tablename__ = 'workflows'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	workflow_type_id: MappedColumn[str] = mapped_column(Enum(WorkflowType) , nullable = False)
	name: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	applicationowner: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	version: MappedColumn[int] = mapped_column(Integer , nullable = False)
	isactive: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)