from typing import Any, List

from ....schemas.gu.validatorstep import ValidatorStepSchema
from .abstraction import IValidatorStepFactory, IValidatorStepSerializer
from .entity import ValidatorStepEntity

class ValidatorStepSerializer(IValidatorStepSerializer):
	def __init__(self, factory: IValidatorStepFactory):
		self.schema = ValidatorStepSchema
		self.factory = factory

	def serialize(self, validatorstep: ValidatorStepEntity):
		model = self.factory.entity_to_model(validatorstep)
		return self.schema().dump(model)

	def serialize_many(
		self, validatorsteps: List[ValidatorStepEntity]
	) -> Any:
		model_list = map(
			lambda validatorstep: self.factory.entity_to_model(validatorstep),
			validatorsteps
		)
		return self.schema(many=True).dump(list(model_list))