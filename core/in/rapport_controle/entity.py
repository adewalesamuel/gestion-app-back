from dataclasses import dataclass

@dataclass
class RapportControleEntity:
	id: int | None
	controle_id: int | None
	utilisateur_id: int | None
	date_rapport: str | None
	observations: str | None
	url_document: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None