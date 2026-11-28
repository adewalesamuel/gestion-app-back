import dateutil
from datetime import datetime

from ....models.re.payment_type import PaymentType
from .abstraction import IPaymentTypeFactory
from .entity import PaymentTypeEntity

class PaymentTypeFactory(IPaymentTypeFactory):
	def __int__(self):
		pass

	def entity_to_model(self, payment_type: PaymentTypeEntity) -> PaymentType:
		return PaymentType(
			id=payment_type.id,
			code=payment_type.code,
			label=payment_type.label,
			description=payment_type.description,
			logoUrl=payment_type.logoUrl,
			active=payment_type.active,
			displayOrder=payment_type.displayOrder,
			deleted=payment_type.deleted,
			created_at=self.parse_str_to_date(payment_type.created_at),
			updated_at=self.parse_str_to_date(payment_type.updated_at),
			deleted_at=self.parse_str_to_date(payment_type.deleted_at),
		)

	def model_to_entity(self, model: PaymentType) -> PaymentTypeEntity:
		return PaymentTypeEntity(
			id=model.id,
			code=model.code,
			label=model.label,
			description=model.description,
			logoUrl=model.logoUrl,
			active=model.active,
			displayOrder=model.displayOrder,
			deleted=model.deleted,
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