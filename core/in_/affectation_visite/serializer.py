from typing import Any, List

from ....schemas.in_.affectation_visite import AffectationVisiteSchema
from .abstraction import IAffectationVisiteFactory, IAffectationVisiteSerializer
from .entity import AffectationVisiteEntity

class AffectationVisiteSerializer(IAffectationVisiteSerializer):
	def __init__(self, factory: IAffectationVisiteFactory):
		self.schema = AffectationVisiteSchema
		self.factory = factory

	def serialize(self, affectation_visite: AffectationVisiteEntity):
		model = self.factory.entity_to_model(affectation_visite)
		return self.schema().dump(model)

	def serialize_many(
		self, affectation_visites: List[AffectationVisiteEntity]
	) -> Any:
		model_list = map(
			lambda affectation_visite: self.factory.entity_to_model(affectation_visite),
			affectation_visites
		)
		return self.schema(many=True).dump(list(model_list))