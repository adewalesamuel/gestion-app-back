from typing import Any, List

from ....schemas.in_.navire import NavireSchema
from .abstraction import INavireFactory, INavireSerializer
from .entity import NavireEntity

class NavireSerializer(INavireSerializer):
	def __init__(self, factory: INavireFactory):
		self.schema = NavireSchema
		self.factory = factory

	def serialize(self, navire: NavireEntity):
		model = self.factory.entity_to_model(navire)
		return self.schema().dump(model)

	def serialize_many(
		self, navires: List[NavireEntity]
	) -> Any:
		model_list = map(
			lambda navire: self.factory.entity_to_model(navire),
			navires
		)
		return self.schema(many=True).dump(list(model_list))