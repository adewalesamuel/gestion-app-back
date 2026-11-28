from dataclasses import dataclass

@dataclass
class VisiteEntity:
	id: int | None
	demande_visite_id: int | None
	navire_id: int | None
	date_visite: str | None
	statut: str | None
	motif: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None