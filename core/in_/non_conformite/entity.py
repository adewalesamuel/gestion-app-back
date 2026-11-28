from dataclasses import dataclass

@dataclass
class NonConformiteEntity:
	id: int | None
	rapport_visite_id: int | None
	description: str | None
	gravite: str | None
	mesure_corretive: str | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None