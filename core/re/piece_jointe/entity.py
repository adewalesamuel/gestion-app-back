from dataclasses import dataclass

@dataclass
class PieceJointeEntity:
	id: int | None
	ordre_recette_id: int | None
	url: str | None
	nom_fichier: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None