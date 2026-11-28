from dataclasses import dataclass

@dataclass
class DocumentEntity:
	id: int | None
	nom: str | None
	description: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None