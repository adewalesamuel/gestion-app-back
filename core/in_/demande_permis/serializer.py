from typing import Any, List

from ....schemas.in_.demande_permis import DemandePermisSchema
from .abstraction import IDemandePermisFactory, IDemandePermisSerializer
from .entity import DemandePermisEntity

class DemandePermisSerializer(IDemandePermisSerializer):
	def __init__(self, factory: IDemandePermisFactory):
		self.schema = DemandePermisSchema
		self.factory = factory

	def serialize(self, demande_permis: DemandePermisEntity):
		model = self.factory.entity_to_model(demande_permis)
		return self.schema().dump(model)

	def serialize_many(
		self, demande_permiss: List[DemandePermisEntity]
	) -> Any:
		model_list = map(
			lambda demande_permis: self.factory.entity_to_model(demande_permis),
			demande_permiss
		)
		return self.schema(many=True).dump(list(model_list))