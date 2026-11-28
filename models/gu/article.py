from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base

class Article(Base):
	__tablename__ = 'articles'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	category_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('categorys.id', ondelete='CASCADE'), nullable = False)
	category = relationship('Category', back_populates = 'articles')
	user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'articles')
	image: Mapped[str] = mapped_column(String(225) , nullable = False)
	title: Mapped[str] = mapped_column(String(225) , nullable = False)
	description: Mapped[str] = mapped_column(Text , nullable = True)
	slug: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	published: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	username: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	createdby: Mapped[str] = mapped_column(String(225) , nullable = True)
	updatedby: Mapped[str] = mapped_column(String(225) , nullable = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)