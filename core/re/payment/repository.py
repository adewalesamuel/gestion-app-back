from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.payment import Payment
from .abstraction import IPaymentFactory, IPaymentRepository
from .entity import PaymentEntity

class PaymentRepository(IPaymentRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPaymentFactory
	):
		self.model = Payment
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PaymentEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		payments = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(payments)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentEntity], dict[str, Any]]:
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
		payments =  payments = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		payment_list = list(payments)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(payment_list[:]),
			'total': total,
		}

		return (
			payment_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PaymentEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		payment = self.factory.model_to_entity(model)
		return payment
	
	def save(self, payment: PaymentEntity) -> PaymentEntity:
		model = self.model()
		
		model.referenceId = payment.referenceId or model.referenceId
		model.amount = payment.amount or model.amount
		model.sourceType = payment.sourceType or model.sourceType
		model.paymentMethod = payment.paymentMethod or model.paymentMethod
		model.comment = payment.comment or model.comment
		model.extraFields = payment.extraFields or model.extraFields
		model.status = payment.status or model.status
		
		self.session.add(model)
		self.session.commit()

		payment = self.factory.model_to_entity(model)

		return payment

	def update(self, id: int, payment: PaymentEntity) -> PaymentEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return payment
		
		model.referenceId = payment.referenceId or model.referenceId
		model.amount = payment.amount or model.amount
		model.sourceType = payment.sourceType or model.sourceType
		model.paymentMethod = payment.paymentMethod or model.paymentMethod
		model.comment = payment.comment or model.comment
		model.extraFields = payment.extraFields or model.extraFields
		model.status = payment.status or model.status
		
		self.session.commit()

		payment = self.factory.model_to_entity(model)

		return payment

	def delete(self, id: int) -> PaymentEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		payment = self.factory.model_to_entity(model)

		if model is None: return payment

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return payment