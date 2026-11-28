from typing import Any, List

from ....schemas.rc.rendement import RendementSchema
from .abstraction import IRendementFactory, IRendementSerializer
from .entity import RendementEntity

class RendementSerializer(IRendementSerializer):
	def __init__(self, factory: IRendementFactory):
		self.schema = RendementSchema
		self.factory = factory

	def serialize(self, rendement: RendementEntity):
		model = self.factory.entity_to_model(rendement)
		return self.schema().dump(model)

	def serialize_many(
		self, rendements: List[RendementEntity]
	) -> Any:
		model_list = map(
			lambda rendement: self.factory.entity_to_model(rendement),
			rendements
		)
		return self.schema(many=True).dump(list(model_list))