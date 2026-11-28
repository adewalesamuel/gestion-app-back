from dataclasses import dataclass

@dataclass
class PartenaireCommercialEntity:
	id: int | None
	nom: str | None
	typeActivite: str | None
	nationalite: str | None
	naturePartenariat: str | None
	adresse: dict | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None