from dataclasses import dataclass

from ...auth.entity import AuthEntity

@dataclass
class UserEntity(AuthEntity):
	id: int | None
	username: str | None
	full_name: str | None
	email: str | None
	passowrd: str | None
	status: str | None
	metadata_: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None