from typing import Any, List

from ....schemas.in_.rapport_visite import RapportVisiteSchema
from .abstraction import IRapportVisiteFactory, IRapportVisiteSerializer
from .entity import RapportVisiteEntity

class RapportVisiteSerializer(IRapportVisiteSerializer):
	def __init__(self, factory: IRapportVisiteFactory):
		self.schema = RapportVisiteSchema
		self.factory = factory

	def serialize(self, rapport_visite: RapportVisiteEntity):
		model = self.factory.entity_to_model(rapport_visite)
		return self.schema().dump(model)

	def serialize_many(
		self, rapport_visites: List[RapportVisiteEntity]
	) -> Any:
		model_list = map(
			lambda rapport_visite: self.factory.entity_to_model(rapport_visite),
			rapport_visites
		)
		return self.schema(many=True).dump(list(model_list))