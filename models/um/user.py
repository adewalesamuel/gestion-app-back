from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base
from ...core.um.enum import UserStatus

class User(Base):
	__tablename__ = 'users'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	username: Mapped[str] = mapped_column(String(225) , unique = True, nullable = True)
	full_name: Mapped[str] = mapped_column(String(225) , nullable = True)
	email: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	passowrd: Mapped[str] = mapped_column(String(225) , nullable = False)
	status: Mapped[str] = mapped_column(Enum(UserStatus), nullable = True)
	metadata_: Mapped[dict] = mapped_column(JSON , nullable = True)
	email_verified_at: Mapped[datetime] = mapped_column(DateTime, default = None, nullable = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)