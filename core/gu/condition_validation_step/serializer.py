from typing import Any, List

from ....schemas.gu.condition_validation_step import ConditionValidationStepSchema
from .abstraction import IConditionValidationStepFactory, IConditionValidationStepSerializer
from .entity import ConditionValidationStepEntity

class ConditionValidationStepSerializer(IConditionValidationStepSerializer):
	def __init__(self, factory: IConditionValidationStepFactory):
		self.schema = ConditionValidationStepSchema
		self.factory = factory

	def serialize(self, condition_validation_step: ConditionValidationStepEntity):
		model = self.factory.entity_to_model(condition_validation_step)
		return self.schema().dump(model)

	def serialize_many(
		self, condition_validation_steps: List[ConditionValidationStepEntity]
	) -> Any:
		model_list = map(
			lambda condition_validation_step: self.factory.entity_to_model(condition_validation_step),
			condition_validation_steps
		)
		return self.schema(many=True).dump(list(model_list))