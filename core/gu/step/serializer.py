from typing import Any, List

from ....schemas.gu.step import StepSchema
from .abstraction import IStepFactory, IStepSerializer
from .entity import StepEntity

class StepSerializer(IStepSerializer):
	def __init__(self, factory: IStepFactory):
		self.schema = StepSchema
		self.factory = factory

	def serialize(self, step: StepEntity):
		model = self.factory.entity_to_model(step)
		return self.schema().dump(model)

	def serialize_many(
		self, steps: List[StepEntity]
	) -> Any:
		model_list = map(
			lambda step: self.factory.entity_to_model(step),
			steps
		)
		return self.schema(many=True).dump(list(model_list))