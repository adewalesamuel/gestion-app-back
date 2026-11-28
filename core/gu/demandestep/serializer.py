from typing import Any, List

from ....schemas.gu.demandestep import DemandeStepSchema
from .abstraction import IDemandeStepFactory, IDemandeStepSerializer
from .entity import DemandeStepEntity

class DemandeStepSerializer(IDemandeStepSerializer):
	def __init__(self, factory: IDemandeStepFactory):
		self.schema = DemandeStepSchema
		self.factory = factory

	def serialize(self, demandestep: DemandeStepEntity):
		model = self.factory.entity_to_model(demandestep)
		return self.schema().dump(model)

	def serialize_many(
		self, demandesteps: List[DemandeStepEntity]
	) -> Any:
		model_list = map(
			lambda demandestep: self.factory.entity_to_model(demandestep),
			demandesteps
		)
		return self.schema(many=True).dump(list(model_list))