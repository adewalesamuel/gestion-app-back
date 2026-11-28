from dataclasses import dataclass

@dataclass
class PersonneEntity:
	id: int | None
	classification_id: int | None
	type: str | None
	nom: str | None
	prenoms: str | None
	dateNaissance: str | None
	lieuNaissance: str | None
	nationalite: str | None
	filiation: str | None
	contacts: dict | None
	adresse: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None