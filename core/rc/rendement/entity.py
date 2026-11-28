from dataclasses import dataclass

@dataclass
class RendementEntity:
	id: int | None
	annee: int | None
	tonnageManutentionne: int | None
	nombreNaviresConsignes: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None