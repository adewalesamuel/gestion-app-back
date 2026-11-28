from dataclasses import dataclass

@dataclass
class FamilyEntity:
	id: int | None
	family_id: int | None
	title: str | None
	description: str | None
	price: str | None
	code: str | None
	createdby: str | None
	updatedby: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None