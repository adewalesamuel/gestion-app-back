from typing import Any, List

from ....schemas.in_.permis import PermisSchema
from .abstraction import IPermisFactory, IPermisSerializer
from .entity import PermisEntity

class PermisSerializer(IPermisSerializer):
	def __init__(self, factory: IPermisFactory):
		self.schema = PermisSchema
		self.factory = factory

	def serialize(self, permis: PermisEntity):
		model = self.factory.entity_to_model(permis)
		return self.schema().dump(model)

	def serialize_many(
		self, permiss: List[PermisEntity]
	) -> Any:
		model_list = map(
			lambda permis: self.factory.entity_to_model(permis),
			permiss
		)
		return self.schema(many=True).dump(list(model_list))