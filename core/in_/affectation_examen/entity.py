from dataclasses import dataclass

@dataclass
class AffectationExamenEntity:
	id: int | None
	examen_id: int | None
	utilisateur_id: int | None
	role: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None