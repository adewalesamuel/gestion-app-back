from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Family(Base):
	__tablename__ = 'familys'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	family_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('familys.id', ondelete='CASCADE'), nullable = False)
	family = relationship('Family', back_populates = 'familys', remote_side=[id])
	title: Mapped[str] = mapped_column(String(225) , nullable = False)
	description: Mapped[str] = mapped_column(Text , nullable = True)
	price: Mapped[str] = mapped_column(String(225) , nullable = False)
	code: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	createdby: Mapped[str] = mapped_column(String(225) , nullable = True)
	updatedby: Mapped[str] = mapped_column(String(225) , nullable = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)