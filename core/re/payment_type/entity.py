from dataclasses import dataclass

@dataclass
class PaymentTypeEntity:
	id: int | None
	code: str | None
	label: str | None
	description: str | None
	logoUrl: str | None
	active: bool | None
	displayOrder: int | None
	deleted: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None