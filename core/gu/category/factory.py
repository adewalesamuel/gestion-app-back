import dateutil
from datetime import datetime

from ....models.gu.category import Category
from .abstraction import ICategoryFactory
from .entity import CategoryEntity

class CategoryFactory(ICategoryFactory):
	def __int__(self):
		pass

	def entity_to_model(self, category: CategoryEntity) -> Category:
		return Category(
			id=category.id,
			category_id=category.category_id,
			categoryname=category.categoryname,
			createdby=category.createdby,
			updatedby=category.updatedby,
			created_at=self.parse_str_to_date(category.created_at),
			updated_at=self.parse_str_to_date(category.updated_at),
			deleted_at=self.parse_str_to_date(category.deleted_at),
		)

	def model_to_entity(self, model: Category) -> CategoryEntity:
		return CategoryEntity(
			id=model.id,
			category_id=model.category_id,
			categoryname=model.categoryname,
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