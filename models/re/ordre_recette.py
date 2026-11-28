from datetime import datetime, date, time
	
from sqlalchemy import (
	Column, Integer, BigInteger, String, Text, 
	DateTime, Date, Time, DateTime, Boolean, JSON, 
	Enum, ForeignKey, func, text, inspect
)
from sqlalchemy.orm import MappedColumn, relationship, mapped_column
from ...db import Base
from ...core.re.enum import (
	TaxpayerType,
	Currency,
	SettlementStatus,
	PaymentSourceType,
	ReceiptNature,
)

class OrdreRecette(Base):
	__tablename__ = 'ordre_recettes'

	id: MappedColumn[int] = mapped_column(BigInteger, primary_key = True, autoincrement=True)
	nomContribuable: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	typeContribuable: MappedColumn[str] = mapped_column(Enum(TaxpayerType) , nullable = False)
	emailContribuable: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	telephoneContribuable: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	natureRecette: MappedColumn[str] = mapped_column(Enum(ReceiptNature) , nullable = False)
	montantTotal: MappedColumn[int] = mapped_column(Integer , nullable = False)
	montantPaye: MappedColumn[int] = mapped_column(Integer , nullable = False)
	montantRestant: MappedColumn[int] = mapped_column(Integer , nullable = False)
	devise: MappedColumn[str] = mapped_column(Enum(Currency) , nullable = False)
	dateEcheance: MappedColumn[date] = mapped_column(Date , nullable = False)
	statut: MappedColumn[str] = mapped_column(Enum(SettlementStatus) , nullable = False)
	dateCreation: MappedColumn[date] = mapped_column(Date , nullable = False)
	dateValidation: MappedColumn[date] = mapped_column(Date , nullable = False)
	source: MappedColumn[str] = mapped_column(Enum(PaymentSourceType) , nullable = False)
	referenceDemandeSource: MappedColumn[str] = mapped_column(String(225) , nullable = False)
	creeParUtilisateur: MappedColumn[bool] = mapped_column(Boolean , nullable = False, default = True)
	created_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = False, server_default = func.now())
	updated_at: MappedColumn[datetime] = mapped_column(DateTime, onupdate=func.now(), nullable=True)
	deleted_at: MappedColumn[datetime] = mapped_column(DateTime, nullable = True, default = None)