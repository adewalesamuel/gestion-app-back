from typing import Any, List

from ....schemas.gu.article import ArticleSchema
from .abstraction import IArticleFactory, IArticleSerializer
from .entity import ArticleEntity

class ArticleSerializer(IArticleSerializer):
	def __init__(self, factory: IArticleFactory):
		self.schema = ArticleSchema
		self.factory = factory

	def serialize(self, article: ArticleEntity):
		model = self.factory.entity_to_model(article)
		return self.schema().dump(model)

	def serialize_many(
		self, articles: List[ArticleEntity]
	) -> Any:
		model_list = map(
			lambda article: self.factory.entity_to_model(article),
			articles
		)
		return self.schema(many=True).dump(list(model_list))