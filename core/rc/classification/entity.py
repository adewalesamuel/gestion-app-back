from dataclasses import dataclass

@dataclass
class ClassificationEntity:
	id: int | None
	classification_id: int | None
	code: str | None
	libelle: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None