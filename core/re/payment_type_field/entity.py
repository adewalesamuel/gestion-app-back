from dataclasses import dataclass

@dataclass
class PaymentTypeFieldEntity:
	id: int | None
	payment_type_id: int | None
	fieldName: str | None
	fieldLabel: str | None
	fieldType: str | None
	required: bool | None
	displayOrder: int | None
	placeholder: str | None
	logoUrl: str | None
	deleted: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None