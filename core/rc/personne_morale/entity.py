from dataclasses import dataclass

@dataclass
class PersonneMoraleEntity:
	id: int | None
	classification_id: int | None
	type: str | None
	nomSociete: str | None
	formeJuridique: str | None
	dateCreation: str | None
	siegeSocial: str | None
	canalVHF: str | None
	portsActvites: dict | None
	capitalSocial: int | None
	partIvoirienne: int | None
	compteContribuable: str | None
	actifs: dict | None
	compteBancaires: dict | None
	partenaires: dict | None
	investissementPrevisionnels: dict | None
	representants: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None