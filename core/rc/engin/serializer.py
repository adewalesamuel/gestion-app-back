from typing import Any, List

from ....schemas.rc.engin import EnginSchema
from .abstraction import IEnginFactory, IEnginSerializer
from .entity import EnginEntity

class EnginSerializer(IEnginSerializer):
	def __init__(self, factory: IEnginFactory):
		self.schema = EnginSchema
		self.factory = factory

	def serialize(self, engin: EnginEntity):
		model = self.factory.entity_to_model(engin)
		return self.schema().dump(model)

	def serialize_many(
		self, engins: List[EnginEntity]
	) -> Any:
		model_list = map(
			lambda engin: self.factory.entity_to_model(engin),
			engins
		)
		return self.schema(many=True).dump(list(model_list))