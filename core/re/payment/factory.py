import dateutil
from datetime import datetime

from ....models.re.payment import Payment
from .abstraction import IPaymentFactory
from .entity import PaymentEntity

class PaymentFactory(IPaymentFactory):
	def __int__(self):
		pass

	def entity_to_model(self, payment: PaymentEntity) -> Payment:
		return Payment(
			id=payment.id,
			referenceId=payment.referenceId,
			amount=payment.amount,
			sourceType=payment.sourceType,
			paymentMethod=payment.paymentMethod,
			comment=payment.comment,
			extraFields=payment.extraFields,
			status=payment.status,
			created_at=self.parse_str_to_date(payment.created_at),
			updated_at=self.parse_str_to_date(payment.updated_at),
			deleted_at=self.parse_str_to_date(payment.deleted_at),
		)

	def model_to_entity(self, model: Payment) -> PaymentEntity:
		return PaymentEntity(
			id=model.id,
			referenceId=model.referenceId,
			amount=model.amount,
			sourceType=model.sourceType,
			paymentMethod=model.paymentMethod,
			comment=model.comment,
			extraFields=model.extraFields,
			status=model.status,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None