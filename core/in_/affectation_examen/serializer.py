from typing import Any, List

from ....schemas.in_.affectation_examen import AffectationExamenSchema
from .abstraction import IAffectationExamenFactory, IAffectationExamenSerializer
from .entity import AffectationExamenEntity

class AffectationExamenSerializer(IAffectationExamenSerializer):
	def __init__(self, factory: IAffectationExamenFactory):
		self.schema = AffectationExamenSchema
		self.factory = factory

	def serialize(self, affectation_examen: AffectationExamenEntity):
		model = self.factory.entity_to_model(affectation_examen)
		return self.schema().dump(model)

	def serialize_many(
		self, affectation_examens: List[AffectationExamenEntity]
	) -> Any:
		model_list = map(
			lambda affectation_examen: self.factory.entity_to_model(affectation_examen),
			affectation_examens
		)
		return self.schema(many=True).dump(list(model_list))