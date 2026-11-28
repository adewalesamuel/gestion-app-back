from dataclasses import dataclass

@dataclass
class ControleEntity:
	id: int | None
	navire_id: int | None
	date_controle: str | None
	statut: str | None
	motif: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None