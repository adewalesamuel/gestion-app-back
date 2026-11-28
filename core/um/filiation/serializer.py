from typing import Any, List

from ....schemas.um.filiation import FiliationSchema
from .abstraction import IFiliationFactory, IFiliationSerializer
from .entity import FiliationEntity

class FiliationSerializer(IFiliationSerializer):
	def __init__(self, factory: IFiliationFactory):
		self.schema = FiliationSchema
		self.factory = factory

	def serialize(self, filiation: FiliationEntity):
		model = self.factory.entity_to_model(filiation)
		return self.schema().dump(model)

	def serialize_many(
		self, filiations: List[FiliationEntity]
	) -> Any:
		model_list = map(
			lambda filiation: self.factory.entity_to_model(filiation),
			filiations
		)
		return self.schema(many=True).dump(list(model_list))