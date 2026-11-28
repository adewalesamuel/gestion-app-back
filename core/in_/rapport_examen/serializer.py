from typing import Any, List

from ....schemas.in_.rapport_examen import RapportExamenSchema
from .abstraction import IRapportExamenFactory, IRapportExamenSerializer
from .entity import RapportExamenEntity

class RapportExamenSerializer(IRapportExamenSerializer):
	def __init__(self, factory: IRapportExamenFactory):
		self.schema = RapportExamenSchema
		self.factory = factory

	def serialize(self, rapport_examen: RapportExamenEntity):
		model = self.factory.entity_to_model(rapport_examen)
		return self.schema().dump(model)

	def serialize_many(
		self, rapport_examens: List[RapportExamenEntity]
	) -> Any:
		model_list = map(
			lambda rapport_examen: self.factory.entity_to_model(rapport_examen),
			rapport_examens
		)
		return self.schema(many=True).dump(list(model_list))