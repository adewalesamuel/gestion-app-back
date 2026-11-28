from dataclasses import dataclass

@dataclass
class ActifEntity:
	id: int | None
	typeActif: str | None
	description: str | None
	valeur: int | None
	dateAcquisition: str | None
	categorie: str | None
	designation: str | None
	propriete: str | None
	nombre: int | None
	situationGeographique: str | None
	capaciteSuperficie: str | None
	piecesJustificatives: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None