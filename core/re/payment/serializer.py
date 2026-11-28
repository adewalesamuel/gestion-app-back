from typing import Any, List

from ....schemas.re.payment import PaymentSchema
from .abstraction import IPaymentFactory, IPaymentSerializer
from .entity import PaymentEntity

class PaymentSerializer(IPaymentSerializer):
	def __init__(self, factory: IPaymentFactory):
		self.schema = PaymentSchema
		self.factory = factory

	def serialize(self, payment: PaymentEntity):
		model = self.factory.entity_to_model(payment)
		return self.schema().dump(model)

	def serialize_many(
		self, payments: List[PaymentEntity]
	) -> Any:
		model_list = map(
			lambda payment: self.factory.entity_to_model(payment),
			payments
		)
		return self.schema(many=True).dump(list(model_list))