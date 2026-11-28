from typing import Any, List

from ....schemas.gu.config_assignation import ConfigAssignationSchema
from .abstraction import IConfigAssignationFactory, IConfigAssignationSerializer
from .entity import ConfigAssignationEntity

class ConfigAssignationSerializer(IConfigAssignationSerializer):
	def __init__(self, factory: IConfigAssignationFactory):
		self.schema = ConfigAssignationSchema
		self.factory = factory

	def serialize(self, config_assignation: ConfigAssignationEntity):
		model = self.factory.entity_to_model(config_assignation)
		return self.schema().dump(model)

	def serialize_many(
		self, config_assignations: List[ConfigAssignationEntity]
	) -> Any:
		model_list = map(
			lambda config_assignation: self.factory.entity_to_model(config_assignation),
			config_assignations
		)
		return self.schema(many=True).dump(list(model_list))