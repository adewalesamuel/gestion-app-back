from typing import Any, List

from ....schemas.rc.masse_salariale import MasseSalarialeSchema
from .abstraction import IMasseSalarialeFactory, IMasseSalarialeSerializer
from .entity import MasseSalarialeEntity

class MasseSalarialeSerializer(IMasseSalarialeSerializer):
	def __init__(self, factory: IMasseSalarialeFactory):
		self.schema = MasseSalarialeSchema
		self.factory = factory

	def serialize(self, masse_salariale: MasseSalarialeEntity):
		model = self.factory.entity_to_model(masse_salariale)
		return self.schema().dump(model)

	def serialize_many(
		self, masse_salariales: List[MasseSalarialeEntity]
	) -> Any:
		model_list = map(
			lambda masse_salariale: self.factory.entity_to_model(masse_salariale),
			masse_salariales
		)
		return self.schema(many=True).dump(list(model_list))