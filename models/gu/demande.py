from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Demande(Base):
	__tablename__ = 'demandes'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demarche_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demarches.id', ondelete='CASCADE'), nullable = False)
	demarche = relationship('Demarche', back_populates = 'demandes')
	demande_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('demandes.id', ondelete='CASCADE'), nullable = False)
	demande = relationship('Demande', back_populates = 'demandes')
	step_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('steps.id', ondelete='CASCADE'), nullable = False)
	step = relationship('Step', back_populates = 'demandes')
	user_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'demandes')
	code: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	codeDemande: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	title: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	price: MappedColumn[int] = mapped_column(Integer , nullable = False)
	status: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	active: MappedColumn[bool] = mapped_column(Boolean , nullable = False)
	position: MappedColumn[int] = mapped_column(Integer , nullable = False)
	payment_id: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)