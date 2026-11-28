from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.bank import Bank
from .abstraction import IBankFactory, IBankRepository
from .entity import BankEntity

class BankRepository(IBankRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IBankFactory
	):
		self.model = Bank
		self.session = session
		self.factory = factory

	def get_all(self) -> List[BankEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		banks = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(banks)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[BankEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		banks =  banks = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		bank_list = list(banks)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(bank_list[:]),
			'total': total,
		}

		return (
			bank_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> BankEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		bank = self.factory.model_to_entity(model)
		return bank
	
	def save(self, bank: BankEntity) -> BankEntity:
		model = self.model()
		
		model.company_info_id = bank.company_info_id or model.company_info_id
		model.name = bank.name or model.name
		model.rib = bank.rib or model.rib
		
		self.session.add(model)
		self.session.commit()

		bank = self.factory.model_to_entity(model)

		return bank

	def update(self, id: int, bank: BankEntity) -> BankEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return bank
		
		model.company_info_id = bank.company_info_id or model.company_info_id
		model.name = bank.name or model.name
		model.rib = bank.rib or model.rib
		
		self.session.commit()

		bank = self.factory.model_to_entity(model)

		return bank

	def delete(self, id: int) -> BankEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		bank = self.factory.model_to_entity(model)

		if model is None: return bank

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return bank