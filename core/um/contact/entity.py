from dataclasses import dataclass

@dataclass
class ContactEntity:
	id: int | None
	profile_id: int | None
	company_info_id: int | None
	type: str | None
	valeur: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None