from dataclasses import dataclass

@dataclass
class ArticleEntity:
	id: int | None
	category_id: int | None
	user_id: int | None
	article_id: int | None
	image: str | None
	title: str | None
	description: str | None
	slug: str | None
	published: bool | None
	username: str | None
	createdby: str | None
	updatedby: str | None
	created_at: str | None
	updated_at: str | None
	deleted_at: str | None