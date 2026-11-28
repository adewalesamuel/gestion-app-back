from dataclasses import dataclass

@dataclass
class DemandeStepEntity:
	id: int | None
	demande_id: int | None
	title: str | None
	position: int | None
	comment: str | None
	active: bool | None
	status: str | None
	endDate: str | None
	conditionValidation: str | None
	isOrderRecette: bool | None
	isOrderRecettePayment: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None