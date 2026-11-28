from dataclasses import dataclass

@dataclass
class FiliationEntity:
	id: int | None
	profile_id: int | None
	fullname: str | None
	parent: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None