from typing import Any, List

from ....schemas.rc.coque import CoqueSchema
from .abstraction import ICoqueFactory, ICoqueSerializer
from .entity import CoqueEntity

class CoqueSerializer(ICoqueSerializer):
	def __init__(self, factory: ICoqueFactory):
		self.schema = CoqueSchema
		self.factory = factory

	def serialize(self, coque: CoqueEntity):
		model = self.factory.entity_to_model(coque)
		return self.schema().dump(model)

	def serialize_many(
		self, coques: List[CoqueEntity]
	) -> Any:
		model_list = map(
			lambda coque: self.factory.entity_to_model(coque),
			coques
		)
		return self.schema(many=True).dump(list(model_list))