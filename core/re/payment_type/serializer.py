from typing import Any, List

from ....schemas.re.payment_type import PaymentTypeSchema
from .abstraction import IPaymentTypeFactory, IPaymentTypeSerializer
from .entity import PaymentTypeEntity

class PaymentTypeSerializer(IPaymentTypeSerializer):
	def __init__(self, factory: IPaymentTypeFactory):
		self.schema = PaymentTypeSchema
		self.factory = factory

	def serialize(self, payment_type: PaymentTypeEntity):
		model = self.factory.entity_to_model(payment_type)
		return self.schema().dump(model)

	def serialize_many(
		self, payment_types: List[PaymentTypeEntity]
	) -> Any:
		model_list = map(
			lambda payment_type: self.factory.entity_to_model(payment_type),
			payment_types
		)
		return self.schema(many=True).dump(list(model_list))