from dataclasses import dataclass

@dataclass
class ClientEntity:
	id: int | None
	nom: str | None
	type: str | None
	email: str | None
	telephone: str | None
	numero_agrement: str | None
	adresse: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None