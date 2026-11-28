from dataclasses import dataclass

@dataclass
class NavireEntity:
	id: int | None
	client_id: int | None
	nom: str | None
	pavilion: str | None
	type: str | None
	imo: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None