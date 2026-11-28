from dataclasses import dataclass

@dataclass
class HygieneEntity:
	id: int | None
	nombreToilettes: int | None
	systemeEauPotable: bool | None
	capaciteReservoirEau: int | None
	systemeEauxUsees: str | None
	systemeVentilation: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None