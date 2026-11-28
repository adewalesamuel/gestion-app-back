from typing import Any, List

from ....schemas.re.reglement import ReglementSchema
from .abstraction import IReglementFactory, IReglementSerializer
from .entity import ReglementEntity

class ReglementSerializer(IReglementSerializer):
	def __init__(self, factory: IReglementFactory):
		self.schema = ReglementSchema
		self.factory = factory

	def serialize(self, reglement: ReglementEntity):
		model = self.factory.entity_to_model(reglement)
		return self.schema().dump(model)

	def serialize_many(
		self, reglements: List[ReglementEntity]
	) -> Any:
		model_list = map(
			lambda reglement: self.factory.entity_to_model(reglement),
			reglements
		)
		return self.schema(many=True).dump(list(model_list))