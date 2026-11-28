from dataclasses import dataclass

@dataclass
class MasseSalarialeEntity:
	id: int | None
	annee: int | None
	administratif: int | None
	technique: int | None
	autres: int | None
	total: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None