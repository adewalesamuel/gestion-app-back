import dateutil
from datetime import datetime

from ...models.article import Article
from .abstraction import IArticleFactory
from .entity import ArticleEntity

class ArticleFactory(IArticleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, article: ArticleEntity) -> Article:
		return Article(
			id=article.id,
			category_id=article.category_id,
			user_id=article.user_id,
			article_id=article.article_id,
			image=article.image,
			title=article.title,
			description=article.description,
			slug=article.slug,
			published=article.published,
			username=article.username,
			createdby=article.createdby,
			updatedby=article.updatedby,
			created_at=self.parse_str_to_date(article.created_at),
			updated_at=self.parse_str_to_date(article.updated_at),
			deleted_at=self.parse_str_to_date(article.deleted_at),
		)

	def model_to_entity(self, model: Article) -> ArticleEntity:
		return ArticleEntity(
			id=model.id,
			category_id=model.category_id,
			user_id=model.user_id,
			article_id=model.article_id,
			image=model.image,
			title=model.title,
			description=model.description,
			slug=model.slug,
			published=model.published,
			username=model.username,
			createdby=model.createdby,
			updatedby=model.updatedby,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None