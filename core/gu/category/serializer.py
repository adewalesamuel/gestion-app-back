from typing import Any, List

from ....schemas.gu.category import CategorySchema
from .abstraction import ICategoryFactory, ICategorySerializer
from .entity import CategoryEntity

class CategorySerializer(ICategorySerializer):
	def __init__(self, factory: ICategoryFactory):
		self.schema = CategorySchema
		self.factory = factory

	def serialize(self, category: CategoryEntity):
		model = self.factory.entity_to_model(category)
		return self.schema().dump(model)

	def serialize_many(
		self, categorys: List[CategoryEntity]
	) -> Any:
		model_list = map(
			lambda category: self.factory.entity_to_model(category),
			categorys
		)
		return self.schema(many=True).dump(list(model_list))