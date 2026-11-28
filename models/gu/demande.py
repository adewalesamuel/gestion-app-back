from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base
from ...core.gu.enum import DemandeStatus

class Demande(Base):
	__tablename__ = 'demandes'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demarche_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('demarches.id', ondelete='CASCADE'), nullable = False)
	demarche = relationship('Demarche', back_populates = 'demandes')
	step_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('steps.id', ondelete='CASCADE'), nullable = False)
	step = relationship('Step', back_populates = 'demandes')
	user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('users.id', ondelete='CASCADE'), nullable = False)
	user = relationship('User', back_populates = 'demandes')
	code: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	codeDemande: Mapped[str] = mapped_column(String(225) , nullable = False)
	title: Mapped[str] = mapped_column(String(225) , nullable = False)
	price: Mapped[int] = mapped_column(Integer , nullable = False)
	status: Mapped[str] = mapped_column(Enum(DemandeStatus), nullable = False)
	active: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	position: Mapped[int] = mapped_column(Integer , nullable = False)
	payment_id: Mapped[str] = mapped_column(String(225) , nullable = False)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)