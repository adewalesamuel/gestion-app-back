from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.rc.enum import HullType

class Coque(Base):
	__tablename__ = 'coques'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	materiau: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	couleur: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	nomnreCoques: MappedColumn[int] = mapped_column(Integer , nullable = False)
	typeCoque: MappedColumn[str] = mapped_column(Enum(HullType) , nullable = False)
	dateProchaineInspection: MappedColumn[date] = mapped_column(Date , nullable = False)
	nature: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	passageASecAnnee: MappedColumn[int] = mapped_column(Integer , nullable = False)
	etatGeneral: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	assechement: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	ouvertureEtanche: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)