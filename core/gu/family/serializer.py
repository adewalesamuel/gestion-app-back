from typing import Any, List

from ....schemas.gu.family import FamilySchema
from .abstraction import IFamilyFactory, IFamilySerializer
from .entity import FamilyEntity

class FamilySerializer(IFamilySerializer):
	def __init__(self, factory: IFamilyFactory):
		self.schema = FamilySchema
		self.factory = factory

	def serialize(self, family: FamilyEntity):
		model = self.factory.entity_to_model(family)
		return self.schema().dump(model)

	def serialize_many(
		self, familys: List[FamilyEntity]
	) -> Any:
		model_list = map(
			lambda family: self.factory.entity_to_model(family),
			familys
		)
		return self.schema(many=True).dump(list(model_list))