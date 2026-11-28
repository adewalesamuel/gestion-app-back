from dataclasses import dataclass

@dataclass
class CompteBancaireEntity:
	id: int | None
	numeroCompte: str | None
	nomBanque: str | None
	codeBanque: str | None
	rib: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None