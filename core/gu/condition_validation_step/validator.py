from typing import Any

from ...schemas.condition_validation_step import ConditionValidationStepSchema
from .abstraction import IConditionValidationStepValidator
from .entity import ConditionValidationStepEntity

class ConditionValidationStepValidator(IConditionValidationStepValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ConditionValidationStepSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ConditionValidationStepEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		condition_validation_step = ConditionValidationStepEntity(
			id=None,
			step_id=data_to_dict.get('step_id', None),
			condition_validation_step_id=data_to_dict.get('condition_validation_step_id', None),
			name=data_to_dict.get('name', None),
			conditionvalidation=data_to_dict.get('conditionvalidation', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return condition_validation_step