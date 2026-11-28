import dateutil
from datetime import datetime

from ...models.condition_validation_step import ConditionValidationStep
from .abstraction import IConditionValidationStepFactory
from .entity import ConditionValidationStepEntity

class ConditionValidationStepFactory(IConditionValidationStepFactory):
	def __int__(self):
		pass

	def entity_to_model(self, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStep:
		return ConditionValidationStep(
			id=condition_validation_step.id,
			step_id=condition_validation_step.step_id,
			condition_validation_step_id=condition_validation_step.condition_validation_step_id,
			name=condition_validation_step.name,
			conditionvalidation=condition_validation_step.conditionvalidation,
			created_at=self.parse_str_to_date(condition_validation_step.created_at),
			updated_at=self.parse_str_to_date(condition_validation_step.updated_at),
			deleted_at=self.parse_str_to_date(condition_validation_step.deleted_at),
		)

	def model_to_entity(self, model: ConditionValidationStep) -> ConditionValidationStepEntity:
		return ConditionValidationStepEntity(
			id=model.id,
			step_id=model.step_id,
			condition_validation_step_id=model.condition_validation_step_id,
			name=model.name,
			conditionvalidation=model.conditionvalidation,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None