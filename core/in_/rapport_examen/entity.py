from dataclasses import dataclass

@dataclass
class RapportExamenEntity:
	id: int | None
	examen_id: int | None
	utilisateur_id: int | None
	date_rapport: str | None
	url_document: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None