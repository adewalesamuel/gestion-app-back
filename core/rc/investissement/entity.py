from dataclasses import dataclass

@dataclass
class InvestissementEntity:
	id: int | None
	typeInvestissement: str | None
	montantPrevu: int | None
	datePrevisionnelle: str | None
	description: str | None
	annee: int | None
	montantPrevisionnel: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None