from dataclasses import dataclass

@dataclass
class DocumentBordEntity:
	id: int | None
	typeDocument: str | None
	numeroDocument: str | None
	dateEmission: str | None
	dateExpiration: str | None
	organismeEmetteur: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None