from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.re.enum import NotificationType, SendStatus

class Notification(Base):
	__tablename__ = 'notifications'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	ordre_recette_id: MappedColumn[int] = mapped_column(BigInteger, ForeignKey('ordre_recettes.id', ondelete='CASCADE'), nullable = False)
	ordre_recette = relationship('OrdreRecette', back_populates = 'notifications')
	type_notification: MappedColumn[str] = mapped_column(Enum(NotificationType) , nullable = False)
	message: MappedColumn[str] = mapped_column(Text , nullable = False)
	destinataire: MappedColumn[str] = mapped_column(Text , nullable = False)
	date_envoi: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut_envoi: MappedColumn[str] = mapped_column(Enum(SendStatus) , nullable = False)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)