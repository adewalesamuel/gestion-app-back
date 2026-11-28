from dataclasses import dataclass

@dataclass
class PersonnePhysiqueEntity:
	id: int | None
	classification_id: int | None
	type: str | None
	nom: str | None
	prenoms: str | None
	dateNaissance: str | None
	lieuNaissance: str | None
	nationalite: str | None
	filiation: str | None
	numeroDocument: str | None
	natureDocument: str | None
	groupeSanguin: str | None
	visage: str | None
	yeux: str | None
	taille: int | None
	poids: int | None
	signesParticuliers: str | None
	contacts: dict | None
	adresse: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None