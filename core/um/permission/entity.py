from dataclasses import dataclass

@dataclass
class PermissionEntity:
	id: int | None
	name: str | None
	description: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None