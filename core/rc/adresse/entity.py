from dataclasses import dataclass

@dataclass
class AdresseEntity:
	id: int | None
	rue: str | None
	numero: str | None
	immeuble: str | None
	etage: str | None
	porte: str | None
	commune: str | None
	quartier: str | None
	ville: str | None
	codePostal: str | None
	pays: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None