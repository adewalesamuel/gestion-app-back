from dataclasses import dataclass

@dataclass
class ProfileEntity:
	id: int | None
	user_id: int | None
	lastname: str | None
	firstname: str | None
	birthdate: str | None
	email: str | None
	nationality: str | None
	activity: str | None
	country: str | None
	city: str | None
	town: str | None
	street: str | None
	district: str | None
	building: str | None
	floor: int | None
	door: int | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None