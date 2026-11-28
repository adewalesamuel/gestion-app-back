from dataclasses import dataclass

@dataclass
class EnginEntity:
	id: int | None
	classification_id: int | None
	proprietaire_id: int | None
	operateur_id: int | None
	nom: str | None
	type: str | None
	immatriculation: str | None
	dateImmatriculation: str | None
	pavillon: str | None
	portEnregistrement: str | None
	anneeConstruction: int | None
	lieuConstruction: str | None
	materiauxConstruction: str | None
	membreEquipage: int | None
	caracteristiques: dict | None
	coque: dict | None
	propulsion: dict | None
	documentsBord: dict | None
	equipementsProtectionIncendie: dict | None
	navigation: dict | None
	hygiene: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None