from typing import Any, List

from ....schemas.in_.controle import ControleSchema
from .abstraction import IControleFactory, IControleSerializer
from .entity import ControleEntity

class ControleSerializer(IControleSerializer):
	def __init__(self, factory: IControleFactory):
		self.schema = ControleSchema
		self.factory = factory

	def serialize(self, controle: ControleEntity):
		model = self.factory.entity_to_model(controle)
		return self.schema().dump(model)

	def serialize_many(
		self, controles: List[ControleEntity]
	) -> Any:
		model_list = map(
			lambda controle: self.factory.entity_to_model(controle),
			controles
		)
		return self.schema(many=True).dump(list(model_list))