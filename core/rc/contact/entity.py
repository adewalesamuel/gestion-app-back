from dataclasses import dataclass

@dataclass
class ContactEntity:
	id: int | None
	type: str | None
	valeur: str | None
	principal: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None