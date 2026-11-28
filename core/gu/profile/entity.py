from dataclasses import dataclass

@dataclass
class ProfileEntity:
	id: int | None
	profile_id: int | None
	role: str | None
	description: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None