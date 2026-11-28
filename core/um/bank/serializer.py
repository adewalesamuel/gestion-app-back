from typing import Any, List

from ....schemas.um.bank import BankSchema
from .abstraction import IBankFactory, IBankSerializer
from .entity import BankEntity

class BankSerializer(IBankSerializer):
	def __init__(self, factory: IBankFactory):
		self.schema = BankSchema
		self.factory = factory

	def serialize(self, bank: BankEntity):
		model = self.factory.entity_to_model(bank)
		return self.schema().dump(model)

	def serialize_many(
		self, banks: List[BankEntity]
	) -> Any:
		model_list = map(
			lambda bank: self.factory.entity_to_model(bank),
			banks
		)
		return self.schema(many=True).dump(list(model_list))