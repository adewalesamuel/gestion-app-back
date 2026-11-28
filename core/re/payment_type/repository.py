from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.payment_type import PaymentType
from .abstraction import IPaymentTypeFactory, IPaymentTypeRepository
from .entity import PaymentTypeEntity

class PaymentTypeRepository(IPaymentTypeRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPaymentTypeFactory
	):
		self.model = PaymentType
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PaymentTypeEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		payment_types = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(payment_types)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeEntity], dict[str, Any]]:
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
		payment_types =  payment_types = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		payment_type_list = list(payment_types)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(payment_type_list[:]),
			'total': total,
		}

		return (
			payment_type_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PaymentTypeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		payment_type = self.factory.model_to_entity(model)
		return payment_type
	
	def save(self, payment_type: PaymentTypeEntity) -> PaymentTypeEntity:
		model = self.model()
		
		model.code = payment_type.code or model.code
		model.label = payment_type.label or model.label
		model.description = payment_type.description or model.description
		model.logoUrl = payment_type.logoUrl or model.logoUrl
		model.active = payment_type.active or model.active
		model.displayOrder = payment_type.displayOrder or model.displayOrder
		model.deleted = payment_type.deleted or model.deleted
		
		self.session.add(model)
		self.session.commit()

		payment_type = self.factory.model_to_entity(model)

		return payment_type

	def update(self, id: int, payment_type: PaymentTypeEntity) -> PaymentTypeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return payment_type
		
		model.code = payment_type.code or model.code
		model.label = payment_type.label or model.label
		model.description = payment_type.description or model.description
		model.logoUrl = payment_type.logoUrl or model.logoUrl
		model.active = payment_type.active or model.active
		model.displayOrder = payment_type.displayOrder or model.displayOrder
		model.deleted = payment_type.deleted or model.deleted
		
		self.session.commit()

		payment_type = self.factory.model_to_entity(model)

		return payment_type

	def delete(self, id: int) -> PaymentTypeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		payment_type = self.factory.model_to_entity(model)

		if model is None: return payment_type

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return payment_type