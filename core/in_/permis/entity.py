from dataclasses import dataclass

@dataclass
class PermisEntity:
	id: int | None
	dossier_permis_id: int | None
	examen_id: int | None
	type: str | None
	date_delivrance: str | None
	date_expiration: str | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None