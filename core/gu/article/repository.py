from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.article import Article
from .abstraction import IArticleFactory, IArticleRepository
from .entity import ArticleEntity

class ArticleRepository(IArticleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IArticleFactory
	):
		self.model = Article
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ArticleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		articles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(articles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		articles =  articles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		article_list = list(articles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(article_list[:]),
			'total': total,
		}

		return (
			article_list, 
			meta_data
		)
		
	def get_all_by_user_id(self, user_id: int) -> List[ArticleEntity]:
		models = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
			.order_by(self.model.created_at.desc())
			.all()
		)
		articles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(articles)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		articles =  articles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		article_list = list(articles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(article_list[:]),
			'total': total,
		}

		return (
			article_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ArticleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		article = self.factory.model_to_entity(model)
		return article
	
	def get_by_user_id(
		self, id: int, user_id: int
	) -> ArticleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		article = self.factory.model_to_entity(model)
		return article
	
	def save(self, article: ArticleEntity) -> ArticleEntity:
		model = self.model()
		
		model.category_id = article.category_id or model.category_id
		model.user_id = article.user_id or model.user_id
		model.article_id = article.article_id or model.article_id
		model.image = article.image or model.image
		model.title = article.title or model.title
		model.description = article.description or model.description
		model.slug = article.slug or model.slug
		model.published = article.published or model.published
		model.username = article.username or model.username
		model.createdby = article.createdby or model.createdby
		model.updatedby = article.updatedby or model.updatedby
		
		self.session.add(model)
		self.session.commit()

		article = self.factory.model_to_entity(model)

		return article

	def update(self, id: int, article: ArticleEntity) -> ArticleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return article
		
		model.category_id = article.category_id or model.category_id
		model.user_id = article.user_id or model.user_id
		model.article_id = article.article_id or model.article_id
		model.image = article.image or model.image
		model.title = article.title or model.title
		model.description = article.description or model.description
		model.slug = article.slug or model.slug
		model.published = article.published or model.published
		model.username = article.username or model.username
		model.createdby = article.createdby or model.createdby
		model.updatedby = article.updatedby or model.updatedby
		
		self.session.commit()

		article = self.factory.model_to_entity(model)

		return article

	def delete(self, id: int) -> ArticleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		article = self.factory.model_to_entity(model)

		if model is None: return article

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return article