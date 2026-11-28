from dataclasses import dataclass

@dataclass
class CompanyInfoEntity:
	id: int | None
	account_id: int | None
	name: str | None
	email: str | None
	city: str | None
	town: str | None
	street: str | None
	building: str | None
	floor: int | None
	door: int | None
	district: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None