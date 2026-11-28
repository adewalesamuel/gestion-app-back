from dataclasses import dataclass

@dataclass
class CategoryEntity:
	id: int | None
	category_id: int | None
	categoryname: str | None
	createdby: str | None
	updatedby: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None