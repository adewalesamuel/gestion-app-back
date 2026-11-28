from dataclasses import dataclass

@dataclass
class PaymentEntity:
	id: int | None
	referenceId: str | None
	amount: int | None
	sourceType: str | None
	paymentMethod: str | None
	comment: str | None
	extraFields: dict | None
	status: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None