from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Profile(Base):
	__tablename__ = 'profiles'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	role: Mapped[str] = mapped_column(String(225) , nullable = False)
	description: Mapped[str] = mapped_column(Text , nullable = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)