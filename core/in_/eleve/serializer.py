from typing import Any, List

from ....schemas.in_.eleve import EleveSchema
from .abstraction import IEleveFactory, IEleveSerializer
from .entity import EleveEntity

class EleveSerializer(IEleveSerializer):
	def __init__(self, factory: IEleveFactory):
		self.schema = EleveSchema
		self.factory = factory

	def serialize(self, eleve: EleveEntity):
		model = self.factory.entity_to_model(eleve)
		return self.schema().dump(model)

	def serialize_many(
		self, eleves: List[EleveEntity]
	) -> Any:
		model_list = map(
			lambda eleve: self.factory.entity_to_model(eleve),
			eleves
		)
		return self.schema(many=True).dump(list(model_list))