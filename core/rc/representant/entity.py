from dataclasses import dataclass

@dataclass
class RepresentantEntity:
	id: int | None
	representant_id: int | None
	fonction: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None