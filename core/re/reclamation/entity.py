from dataclasses import dataclass

@dataclass
class ReclamationEntity:
	id: int | None
	ordre_recette_id: int | None
	numeroReclamation: str | None
	numeroOrdre: str | None
	typeReclamation: str | None
	criticite: str | None
	objet: str | None
	description: str | None
	statut: str | None
	dateCreation: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None