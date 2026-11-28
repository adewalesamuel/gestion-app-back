from dataclasses import dataclass

@dataclass
class DocumentEntity:
	id: int | None
	profile_id: int | None
	type: str | None
	number: str | None
	expired_at: str | None
	doc_link: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None