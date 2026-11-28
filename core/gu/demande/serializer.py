from typing import Any, List

from ....schemas.gu.demande import DemandeSchema
from .abstraction import IDemandeFactory, IDemandeSerializer
from .entity import DemandeEntity

class DemandeSerializer(IDemandeSerializer):
	def __init__(self, factory: IDemandeFactory):
		self.schema = DemandeSchema
		self.factory = factory

	def serialize(self, demande: DemandeEntity):
		model = self.factory.entity_to_model(demande)
		return self.schema().dump(model)

	def serialize_many(
		self, demandes: List[DemandeEntity]
	) -> Any:
		model_list = map(
			lambda demande: self.factory.entity_to_model(demande),
			demandes
		)
		return self.schema(many=True).dump(list(model_list))