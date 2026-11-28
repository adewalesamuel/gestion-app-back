from dataclasses import dataclass

@dataclass
class EleveEntity:
	id: int | None
	client_id: int | None
	nom: str | None
	date_naissance: str | None
	genre: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None