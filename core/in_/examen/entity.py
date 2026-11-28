from dataclasses import dataclass

@dataclass
class ExamenEntity:
	id: int | None
	demande_permis_id: int | None
	type: str | None
	date_examen: str | None
	lieu: str | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None