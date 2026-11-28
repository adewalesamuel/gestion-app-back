from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ..db import Base

class Utilisateur(Base):
	__tablename__ = 'utilisateurs'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	identifiant: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	nom_complet: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	role: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	email: MappedColumn[str] = mapped_column(String(225) , unique = True, nullable = False)
	mot_de_passe: MappedColumn[str] = mapped_column(String(225) , nullable = False)
    email_verified_at: MappedColumn[datetime] = mapped_column(DateTime, default = None)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)