from dataclasses import dataclass

@dataclass
class ConditionValidationStepEntity:
	id: int | None
	step_id: int | None
	condition_validation_step_id: int | None
	name: str | None
	conditionvalidation: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None