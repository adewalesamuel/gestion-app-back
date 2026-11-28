from dataclasses import dataclass

@dataclass
class WorkflowEntity:
	id: int | None
	workflow_type_id: str | None
	name: str | None
	applicationowner: str | None
	version: int | None
	isactive: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None