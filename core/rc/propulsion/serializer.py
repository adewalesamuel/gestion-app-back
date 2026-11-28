from typing import Any, List

from ....schemas.rc.propulsion import PropulsionSchema
from .abstraction import IPropulsionFactory, IPropulsionSerializer
from .entity import PropulsionEntity

class PropulsionSerializer(IPropulsionSerializer):
	def __init__(self, factory: IPropulsionFactory):
		self.schema = PropulsionSchema
		self.factory = factory

	def serialize(self, propulsion: PropulsionEntity):
		model = self.factory.entity_to_model(propulsion)
		return self.schema().dump(model)

	def serialize_many(
		self, propulsions: List[PropulsionEntity]
	) -> Any:
		model_list = map(
			lambda propulsion: self.factory.entity_to_model(propulsion),
			propulsions
		)
		return self.schema(many=True).dump(list(model_list))