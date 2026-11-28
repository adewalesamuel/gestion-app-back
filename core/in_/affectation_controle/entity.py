from dataclasses import dataclass

@dataclass
class AffectationControleEntity:
	id: int | None
	controle_id: int | None
	utilisateur_id: int | None
	role: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None