from dataclasses import dataclass

@dataclass
class StepEntity:
	id: int | None
	name: str | None
	position: int | None
	step_id: int | None
	workflow_id: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None