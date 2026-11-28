from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Classification(Base):
	__tablename__ = 'classifications'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	code: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	libelle: Mapped[str] = mapped_column(String(225) , nullable = False)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)