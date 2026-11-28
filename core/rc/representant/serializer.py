from typing import Any, List

from ....schemas.rc.representant import RepresentantSchema
from .abstraction import IRepresentantFactory, IRepresentantSerializer
from .entity import RepresentantEntity

class RepresentantSerializer(IRepresentantSerializer):
	def __init__(self, factory: IRepresentantFactory):
		self.schema = RepresentantSchema
		self.factory = factory

	def serialize(self, representant: RepresentantEntity):
		model = self.factory.entity_to_model(representant)
		return self.schema().dump(model)

	def serialize_many(
		self, representants: List[RepresentantEntity]
	) -> Any:
		model_list = map(
			lambda representant: self.factory.entity_to_model(representant),
			representants
		)
		return self.schema(many=True).dump(list(model_list))