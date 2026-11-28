from dataclasses import dataclass

@dataclass
class CoqueEntity:
	id: int | None
	materiau: str | None
	couleur: str | None
	nomnreCoques: int | None
	typeCoque: str | None
	dateProchaineInspection: str | None
	nature: str | None
	passageASecAnnee: int | None
	etatGeneral: str | None
	assechement: dict | None
	ouvertureEtanche: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None