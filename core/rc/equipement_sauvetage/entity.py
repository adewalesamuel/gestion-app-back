from dataclasses import dataclass

@dataclass
class EquipementSauvetageEntity:
	id: int | None
	typeEquipement: str | None
	quantite: int | None
	marque: str | None
	modele: str | None
	dateFabrication: str | None
	dateDerniereVerification: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None