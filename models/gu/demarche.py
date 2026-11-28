from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Demarche(Base):
	__tablename__ = 'demarches'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	family_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('familys.id', ondelete='CASCADE'), nullable = False)
	family = relationship('Family', back_populates = 'demarches')
	code: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	title: Mapped[str] = mapped_column(String(225) , nullable = False)
	price: Mapped[int] = mapped_column(Integer , nullable = False)
	description: Mapped[str] = mapped_column(Text , nullable = True)
	fileform: Mapped[str] = mapped_column(String(225) , nullable = False)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)