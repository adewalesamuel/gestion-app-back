from dataclasses import dataclass

@dataclass
class ConfigAssignationEntity:
	id: int | None
	step_id: int | None
	profile_id: int | None
	required: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None