from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base

class EquipementProtection(Base):
	__tablename__ = 'equipement_protections'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	typeEquipement: MappedColumn[str] = mapped_column(Enum('pending', 'canceled', 'validated') , nullable = False)
	marque: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	modele: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	dateFabrication: MappedColumn[date] = mapped_column(Date , nullable = False)
	dateDerniereVerification: MappedColumn[date] = mapped_column(Date , nullable = False)
	dateProchaineVerification: MappedColumn[date] = mapped_column(Date , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)