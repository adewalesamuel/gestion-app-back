from typing import Any, List

from ....schemas.re.creance import CreanceSchema
from .abstraction import ICreanceFactory, ICreanceSerializer
from .entity import CreanceEntity

class CreanceSerializer(ICreanceSerializer):
	def __init__(self, factory: ICreanceFactory):
		self.schema = CreanceSchema
		self.factory = factory

	def serialize(self, creance: CreanceEntity):
		model = self.factory.entity_to_model(creance)
		return self.schema().dump(model)

	def serialize_many(
		self, creances: List[CreanceEntity]
	) -> Any:
		model_list = map(
			lambda creance: self.factory.entity_to_model(creance),
			creances
		)
		return self.schema(many=True).dump(list(model_list))