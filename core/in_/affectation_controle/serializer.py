from typing import Any, List

from ....schemas.in_.affectation_controle import AffectationControleSchema
from .abstraction import IAffectationControleFactory, IAffectationControleSerializer
from .entity import AffectationControleEntity

class AffectationControleSerializer(IAffectationControleSerializer):
	def __init__(self, factory: IAffectationControleFactory):
		self.schema = AffectationControleSchema
		self.factory = factory

	def serialize(self, affectation_controle: AffectationControleEntity):
		model = self.factory.entity_to_model(affectation_controle)
		return self.schema().dump(model)

	def serialize_many(
		self, affectation_controles: List[AffectationControleEntity]
	) -> Any:
		model_list = map(
			lambda affectation_controle: self.factory.entity_to_model(affectation_controle),
			affectation_controles
		)
		return self.schema(many=True).dump(list(model_list))