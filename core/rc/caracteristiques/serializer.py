from typing import Any, List

from ....schemas.rc.caracteristiques import CaracteristiquesSchema
from .abstraction import ICaracteristiquesFactory, ICaracteristiquesSerializer
from .entity import CaracteristiquesEntity

class CaracteristiquesSerializer(ICaracteristiquesSerializer):
	def __init__(self, factory: ICaracteristiquesFactory):
		self.schema = CaracteristiquesSchema
		self.factory = factory

	def serialize(self, caracteristiques: CaracteristiquesEntity):
		model = self.factory.entity_to_model(caracteristiques)
		return self.schema().dump(model)

	def serialize_many(
		self, caracteristiquess: List[CaracteristiquesEntity]
	) -> Any:
		model_list = map(
			lambda caracteristiques: self.factory.entity_to_model(caracteristiques),
			caracteristiquess
		)
		return self.schema(many=True).dump(list(model_list))