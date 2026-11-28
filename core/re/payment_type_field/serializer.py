from typing import Any, List

from ....schemas.re.payment_type_field import PaymentTypeFieldSchema
from .abstraction import IPaymentTypeFieldFactory, IPaymentTypeFieldSerializer
from .entity import PaymentTypeFieldEntity

class PaymentTypeFieldSerializer(IPaymentTypeFieldSerializer):
	def __init__(self, factory: IPaymentTypeFieldFactory):
		self.schema = PaymentTypeFieldSchema
		self.factory = factory

	def serialize(self, payment_type_field: PaymentTypeFieldEntity):
		model = self.factory.entity_to_model(payment_type_field)
		return self.schema().dump(model)

	def serialize_many(
		self, payment_type_fields: List[PaymentTypeFieldEntity]
	) -> Any:
		model_list = map(
			lambda payment_type_field: self.factory.entity_to_model(payment_type_field),
			payment_type_fields
		)
		return self.schema(many=True).dump(list(model_list))