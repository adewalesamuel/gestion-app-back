from dataclasses import dataclass

@dataclass
class ValidatorStepEntity:
	id: int | None
	demandestep_id: int | None
	profile: str | None
	status: str | None
	comment: str | None
	validation: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None