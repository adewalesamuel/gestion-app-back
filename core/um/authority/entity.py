from dataclasses import dataclass

@dataclass
class AuthorityEntity:
	id: int | None
	user_id: int | None
	name: str | None
	description: str | None
	permissions: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None