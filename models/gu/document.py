from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import Mapped, relationship, mapped_column
from ...db import Base
from ...core.gu.enum import DocumentExigence

class GU_Document(Base):
	__tablename__ = 'gu_documents'

	id: Mapped[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	demandestep_id: Mapped[int] = mapped_column(BigInteger, ForeignKey('demandesteps.id', ondelete='CASCADE'), nullable = False)
	demandestep = relationship('DemandeStep', back_populates = 'documents')
	name: Mapped[str] = mapped_column(String(225) , nullable = False)
	code: Mapped[str] = mapped_column(String(225) , unique = True, nullable = False)
	description: Mapped[str] = mapped_column(Text , nullable = True)
	actor: Mapped[str] = mapped_column(String(225) , nullable = False)
	file: Mapped[dict] = mapped_column(JSON , nullable = False)
	extention: Mapped[str] = mapped_column(Enum(DocumentExigence) , nullable = False)
	required: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	applicable: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	nonApplicable: Mapped[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: Mapped[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: Mapped[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: Mapped[datetime] = mapped_column(DateTime, nullable = True, default = None)