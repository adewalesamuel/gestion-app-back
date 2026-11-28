from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.payment_type_field import PaymentTypeField
from .abstraction import IPaymentTypeFieldFactory, IPaymentTypeFieldRepository
from .entity import PaymentTypeFieldEntity

class PaymentTypeFieldRepository(IPaymentTypeFieldRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPaymentTypeFieldFactory
	):
		self.model = PaymentTypeField
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PaymentTypeFieldEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		payment_type_fields = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(payment_type_fields)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeFieldEntity], dict[str, Any]]:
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
		payment_type_fields =  payment_type_fields = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		payment_type_field_list = list(payment_type_fields)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(payment_type_field_list[:]),
			'total': total,
		}

		return (
			payment_type_field_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PaymentTypeFieldEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		payment_type_field = self.factory.model_to_entity(model)
		return payment_type_field
	
	def save(self, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeFieldEntity:
		model = self.model()
		
		model.payment_type_id = payment_type_field.payment_type_id or model.payment_type_id
		model.fieldName = payment_type_field.fieldName or model.fieldName
		model.fieldLabel = payment_type_field.fieldLabel or model.fieldLabel
		model.fieldType = payment_type_field.fieldType or model.fieldType
		model.required = payment_type_field.required or model.required
		model.displayOrder = payment_type_field.displayOrder or model.displayOrder
		model.placeholder = payment_type_field.placeholder or model.placeholder
		model.logoUrl = payment_type_field.logoUrl or model.logoUrl
		model.deleted = payment_type_field.deleted or model.deleted
		
		self.session.add(model)
		self.session.commit()

		payment_type_field = self.factory.model_to_entity(model)

		return payment_type_field

	def update(self, id: int, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeFieldEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return payment_type_field
		
		model.payment_type_id = payment_type_field.payment_type_id or model.payment_type_id
		model.fieldName = payment_type_field.fieldName or model.fieldName
		model.fieldLabel = payment_type_field.fieldLabel or model.fieldLabel
		model.fieldType = payment_type_field.fieldType or model.fieldType
		model.required = payment_type_field.required or model.required
		model.displayOrder = payment_type_field.displayOrder or model.displayOrder
		model.placeholder = payment_type_field.placeholder or model.placeholder
		model.logoUrl = payment_type_field.logoUrl or model.logoUrl
		model.deleted = payment_type_field.deleted or model.deleted
		
		self.session.commit()

		payment_type_field = self.factory.model_to_entity(model)

		return payment_type_field

	def delete(self, id: int) -> PaymentTypeFieldEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		payment_type_field = self.factory.model_to_entity(model)

		if model is None: return payment_type_field

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return payment_type_field