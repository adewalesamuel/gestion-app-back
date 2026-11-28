from dataclasses import dataclass

@dataclass
class TaskEntity:
	id: int | None
	task_id: int | None
	name: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None