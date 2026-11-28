from dataclasses import dataclass

@dataclass
class BankEntity:
	id: int | None
	company_info_id: int | None
	name: str | None
	rib: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None