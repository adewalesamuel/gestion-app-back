from dataclasses import dataclass

@dataclass
class AccountRoleEntity:
	id: int | None
	user_id: int | None
	role: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None