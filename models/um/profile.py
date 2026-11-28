from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class UM_Profile(Base):
	__tablename__ = 'um_profiles'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'profiles')
	lastname: Mapped[str] = mapped_column(String(225) , nullable = False)
	firstname: Mapped[str] = mapped_column(String(225) , nullable = False)
	birthdate: Mapped[date] = mapped_column(Date , nullable = False)
	email: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	nationality: Mapped[str] = mapped_column(String(225) , nullable = False)
	activity: Mapped[str] = mapped_column(String(225) , nullable = False)
	country: Mapped[str] = mapped_column(String(225) , nullable = False)
	city: Mapped[str] = mapped_column(String(225) , nullable = False)
	town: Mapped[str] = mapped_column(String(225) , nullable = False)
	street: Mapped[str] = mapped_column(String(225) , nullable = False)
	district: Mapped[str] = mapped_column(String(225) , nullable = False)
	building: Mapped[str] = mapped_column(String(225) , nullable = False)
	floor: Mapped[int] = mapped_column(Integer , nullable = False)
	door: Mapped[int] = mapped_column(Integer , nullable = False)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)