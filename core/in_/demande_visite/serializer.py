from typing import Any, List

from ....schemas.in_.demande_visite import DemandeVisiteSchema
from .abstraction import IDemandeVisiteFactory, IDemandeVisiteSerializer
from .entity import DemandeVisiteEntity

class DemandeVisiteSerializer(IDemandeVisiteSerializer):
	def __init__(self, factory: IDemandeVisiteFactory):
		self.schema = DemandeVisiteSchema
		self.factory = factory

	def serialize(self, demande_visite: DemandeVisiteEntity):
		model = self.factory.entity_to_model(demande_visite)
		return self.schema().dump(model)

	def serialize_many(
		self, demande_visites: List[DemandeVisiteEntity]
	) -> Any:
		model_list = map(
			lambda demande_visite: self.factory.entity_to_model(demande_visite),
			demande_visites
		)
		return self.schema(many=True).dump(list(model_list))