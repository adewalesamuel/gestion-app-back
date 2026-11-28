from typing import Any

from ....schemas.gu.category import CategorySchema
from .abstraction import ICategoryValidator
from .entity import CategoryEntity

class CategoryValidator(ICategoryValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CategorySchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CategoryEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		category = CategoryEntity(
			id=None,
			category_id=data_to_dict.get('category_id', None),
			categoryname=data_to_dict.get('categoryname', None),
			createdby=data_to_dict.get('createdby', None),
			updatedby=data_to_dict.get('updatedby', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return category