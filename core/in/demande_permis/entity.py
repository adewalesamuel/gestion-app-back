from dataclasses import dataclass

@dataclass
class DemandePermisEntity:
	id: int | None
	client_id: int | None
	date_demande: str | None
	statut: str | None
	motif: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None