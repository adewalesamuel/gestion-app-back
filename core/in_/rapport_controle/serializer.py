from typing import Any, List

from ....schemas.in_.rapport_controle import RapportControleSchema
from .abstraction import IRapportControleFactory, IRapportControleSerializer
from .entity import RapportControleEntity

class RapportControleSerializer(IRapportControleSerializer):
	def __init__(self, factory: IRapportControleFactory):
		self.schema = RapportControleSchema
		self.factory = factory

	def serialize(self, rapport_controle: RapportControleEntity):
		model = self.factory.entity_to_model(rapport_controle)
		return self.schema().dump(model)

	def serialize_many(
		self, rapport_controles: List[RapportControleEntity]
	) -> Any:
		model_list = map(
			lambda rapport_controle: self.factory.entity_to_model(rapport_controle),
			rapport_controles
		)
		return self.schema(many=True).dump(list(model_list))