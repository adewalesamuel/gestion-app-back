from dataclasses import dataclass

@dataclass
class NavigationInfoEntity:
	id: int | None
	zoneNavigation: str | None
	distanceCote: int | None
	nombrePassagersMax: int | None
	navigationNuit: bool | None
	navigationMauvaisTemps: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None