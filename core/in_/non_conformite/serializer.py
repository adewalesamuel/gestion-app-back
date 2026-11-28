from typing import Any, List

from ....schemas.in_.non_conformite import NonConformiteSchema
from .abstraction import INonConformiteFactory, INonConformiteSerializer
from .entity import NonConformiteEntity

class NonConformiteSerializer(INonConformiteSerializer):
	def __init__(self, factory: INonConformiteFactory):
		self.schema = NonConformiteSchema
		self.factory = factory

	def serialize(self, non_conformite: NonConformiteEntity):
		model = self.factory.entity_to_model(non_conformite)
		return self.schema().dump(model)

	def serialize_many(
		self, non_conformites: List[NonConformiteEntity]
	) -> Any:
		model_list = map(
			lambda non_conformite: self.factory.entity_to_model(non_conformite),
			non_conformites
		)
		return self.schema(many=True).dump(list(model_list))