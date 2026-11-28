from dataclasses import dataclass

@dataclass
class DemandeEntity:
	id: int | None
	demarche_id: int | None
	demande_id: int | None
	step_id: int | None
	user_id: int | None
	code: str | None
	codeDemande: str | None
	title: str | None
	price: int | None
	status: str | None
	active: bool | None
	position: int | None
	payment_id: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None