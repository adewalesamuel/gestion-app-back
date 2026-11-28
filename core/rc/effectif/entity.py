from dataclasses import dataclass

@dataclass
class EffectifEntity:
	id: int | None
	annee: int | None
	parCategorie: dict | None
	total: int | None
	nationalites: dict | None
	previsionnel: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None