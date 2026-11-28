from dataclasses import dataclass

@dataclass
class EquipementProtectionEntity:
	id: int | None
	typeEquipement: str | None
	marque: str | None
	modele: str | None
	dateFabrication: str | None
	dateDerniereVerification: str | None
	dateProchaineVerification: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None