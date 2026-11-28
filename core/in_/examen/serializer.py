from typing import Any, List

from ....schemas.in_.examen import ExamenSchema
from .abstraction import IExamenFactory, IExamenSerializer
from .entity import ExamenEntity

class ExamenSerializer(IExamenSerializer):
	def __init__(self, factory: IExamenFactory):
		self.schema = ExamenSchema
		self.factory = factory

	def serialize(self, examen: ExamenEntity):
		model = self.factory.entity_to_model(examen)
		return self.schema().dump(model)

	def serialize_many(
		self, examens: List[ExamenEntity]
	) -> Any:
		model_list = map(
			lambda examen: self.factory.entity_to_model(examen),
			examens
		)
		return self.schema(many=True).dump(list(model_list))