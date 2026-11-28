from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class User(Base):
	__tablename__ = 'users'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	username: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	full_name: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	email: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	passowrd: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	status: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	metadata: MappedColumn[dict] = mapped_column(JSON , nullable = False)
    email_verified_at: MappedColumn[datetime] = mapped_column(DateTime, default = None)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)