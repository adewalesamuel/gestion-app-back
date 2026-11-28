from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Actif(Base):
	__tablename__ = 'actifs'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	typeActif: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	description: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	valeur: MappedColumn[int] = mapped_column(Integer , nullable = False)
	dateAcquisition: MappedColumn[date] = mapped_column(Date , nullable = False)
	categorie: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	designation: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	propriete: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	nombre: MappedColumn[int] = mapped_column(Integer , nullable = False)
	situationGeographique: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	capaciteSuperficie: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	piecesJustificatives: MappedColumn[dict] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)