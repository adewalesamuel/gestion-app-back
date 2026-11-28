from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Profile(Base):
	__tablename__ = 'profiles'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	user_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'profiles')
	lastname: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	firstname: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	birthdate: MappedColumn[date] = mapped_column(Date , nullable = False)
	email: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	nationality: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	activity: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	country: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	city: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	town: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	street: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	district: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	building: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	floor: MappedColumn[int] = mapped_column(Integer , nullable = False)
	door: MappedColumn[int] = mapped_column(Integer , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)