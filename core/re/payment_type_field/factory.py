import dateutil
from datetime import datetime

from ....models.re.payment_type_field import PaymentTypeField
from .abstraction import IPaymentTypeFieldFactory
from .entity import PaymentTypeFieldEntity

class PaymentTypeFieldFactory(IPaymentTypeFieldFactory):
	def __int__(self):
		pass

	def entity_to_model(self, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeField:
		return PaymentTypeField(
			id=payment_type_field.id,
			payment_type_id=payment_type_field.payment_type_id,
			fieldName=payment_type_field.fieldName,
			fieldLabel=payment_type_field.fieldLabel,
			fieldType=payment_type_field.fieldType,
			required=payment_type_field.required,
			displayOrder=payment_type_field.displayOrder,
			placeholder=payment_type_field.placeholder,
			logoUrl=payment_type_field.logoUrl,
			deleted=payment_type_field.deleted,
			created_at=self.parse_str_to_date(payment_type_field.created_at),
			updated_at=self.parse_str_to_date(payment_type_field.updated_at),
			deleted_at=self.parse_str_to_date(payment_type_field.deleted_at),
		)

	def model_to_entity(self, model: PaymentTypeField) -> PaymentTypeFieldEntity:
		return PaymentTypeFieldEntity(
			id=model.id,
			payment_type_id=model.payment_type_id,
			fieldName=model.fieldName,
			fieldLabel=model.fieldLabel,
			fieldType=model.fieldType,
			required=model.required,
			displayOrder=model.displayOrder,
			placeholder=model.placeholder,
			logoUrl=model.logoUrl,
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