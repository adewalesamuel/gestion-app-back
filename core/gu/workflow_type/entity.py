from dataclasses import dataclass

@dataclass
class WorkflowTypeEntity:
	id: int | None
	name: str | None
	code: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None