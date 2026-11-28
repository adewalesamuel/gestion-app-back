from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.category import Category
from .abstraction import ICategoryFactory, ICategoryRepository
from .entity import CategoryEntity

class CategoryRepository(ICategoryRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICategoryFactory
	):
		self.model = Category
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CategoryEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		categorys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(categorys)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CategoryEntity], dict[str, Any]]:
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
		categorys =  categorys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		category_list = list(categorys)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(category_list[:]),
			'total': total,
		}

		return (
			category_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CategoryEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		category = self.factory.model_to_entity(model)
		return category
	
	def save(self, category: CategoryEntity) -> CategoryEntity:
		model = self.model()
		
		model.category_id = category.category_id or model.category_id
		model.categoryname = category.categoryname or model.categoryname
		model.createdby = category.createdby or model.createdby
		model.updatedby = category.updatedby or model.updatedby
		
		self.session.add(model)
		self.session.commit()

		category = self.factory.model_to_entity(model)

		return category

	def update(self, id: int, category: CategoryEntity) -> CategoryEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return category
		
		model.category_id = category.category_id or model.category_id
		model.categoryname = category.categoryname or model.categoryname
		model.createdby = category.createdby or model.createdby
		model.updatedby = category.updatedby or model.updatedby
		
		self.session.commit()

		category = self.factory.model_to_entity(model)

		return category

	def delete(self, id: int) -> CategoryEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		category = self.factory.model_to_entity(model)

		if model is None: return category

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return category