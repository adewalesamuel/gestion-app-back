from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Article(Base):
	__tablename__ = 'articles'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	category_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('categorys.id', ondelete='CASCADE'), nullable = False)
	category = relationship('Category', back_populates = 'articles')
	user_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'articles')
	article_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('articles.id', ondelete='CASCADE'), nullable = False)
	article = relationship('Article', back_populates = 'articles')
	image: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	title: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	description: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	slug: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	published: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	username: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	createdby: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	updatedby: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)