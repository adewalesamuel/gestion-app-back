from dataclasses import dataclass

@dataclass
class PropulsionEntity:
	id: int | None
	typePropulsion: str | None
	nombreMoteurs: int | None
	puissanceTotale: int | None
	carburant: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None