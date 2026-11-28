from dataclasses import dataclass

@dataclass
class DocumentEntity:
	id: int | None
	demandestep_id: int | None
	name: str | None
	code: str | None
	description: str | None
	actor: str | None
	file: dict | None
	extention: str | None
	required: bool | None
	applicable: bool | None
	nonApplicable: bool | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None