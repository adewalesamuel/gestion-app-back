from dataclasses import dataclass

@dataclass
class UserEntity:
	id: int | None
	username: str | None
	full_name: str | None
	email: str | None
	passowrd: str | None
	status: str | None
	metadata: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None