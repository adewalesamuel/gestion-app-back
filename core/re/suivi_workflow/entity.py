from dataclasses import dataclass

@dataclass
class SuiviWorkflowEntity:
	id: int | None
	ordre_recette_id: int | None
	etape_actuelle: str | None
	responsable_actuelle: str | None
	date_etape: str | None
	statut: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None