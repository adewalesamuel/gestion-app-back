from typing import Any

from ...schemas.article import ArticleSchema
from .abstraction import IArticleValidator
from .entity import ArticleEntity

class ArticleValidator(IArticleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ArticleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ArticleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		article = ArticleEntity(
			id=None,
			category_id=data_to_dict.get('category_id', None),
			user_id=data_to_dict.get('user_id', None),
			article_id=data_to_dict.get('article_id', None),
			image=data_to_dict.get('image', None),
			title=data_to_dict.get('title', None),
			description=data_to_dict.get('description', None),
			slug=data_to_dict.get('slug', None),
			published=data_to_dict.get('published', None),
			username=data_to_dict.get('username', None),
			createdby=data_to_dict.get('createdby', None),
			updatedby=data_to_dict.get('updatedby', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return article