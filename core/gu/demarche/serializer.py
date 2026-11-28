from typing import Any, List

from ....schemas.gu.demarche import DemarcheSchema
from .abstraction import IDemarcheFactory, IDemarcheSerializer
from .entity import DemarcheEntity

class DemarcheSerializer(IDemarcheSerializer):
	def __init__(self, factory: IDemarcheFactory):
		self.schema = DemarcheSchema
		self.factory = factory

	def serialize(self, demarche: DemarcheEntity):
		model = self.factory.entity_to_model(demarche)
		return self.schema().dump(model)

	def serialize_many(
		self, demarches: List[DemarcheEntity]
	) -> Any:
		model_list = map(
			lambda demarche: self.factory.entity_to_model(demarche),
			demarches
		)
		return self.schema(many=True).dump(list(model_list))