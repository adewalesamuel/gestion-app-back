from dataclasses import dataclass

@dataclass
class CaracteristiquesEntity:
	id: int | None
	longueurHorstTout: int | None
	largeurHorsTout: int | None
	tirantEau: int | None
	tonnageBrut: int | None
	tonnageNet: int | None
	puissanceMoteur: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None