from dataclasses import dataclass

@dataclass
class DossierPermisEntity:
	id: int | None
	demande_permis_id: int | None
	eleve_id: int | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None