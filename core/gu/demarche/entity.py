from dataclasses import dataclass

@dataclass
class DemarcheEntity:
	id: int | None
	family_id: int | None
	parentDemarche_id: int | None
	code: str | None
	title: str | None
	price: int | None
	description: str | None
	fileform: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None