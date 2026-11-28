from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.rc.enum import CommercialActivityType

class PartenaireCommercial(Base):
	__tablename__ = 'partenaire_commercials'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	nom: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	typeActivite: MappedColumn[str] = mapped_column(Enum(CommercialActivityType) , nullable = False)
	nationalite: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	naturePartenariat: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	adresse: MappedColumn[list] = mapped_column(JSON , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)