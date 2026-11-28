from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.category import Category
from .entity import CategoryEntity

class ICategoryFactory(ABC):
	@abstractmethod
	def entity_to_model(self, category: CategoryEntity) -> Category: ...
	
	@abstractmethod
	def model_to_entity(self, model: Category) -> CategoryEntity: ...

	
class ICategoryValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CategoryEntity: ...


class ICategorySerializer(ABC):
	@abstractmethod
	def serialize(self, category: CategoryEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, categorys: List[CategoryEntity]
	) -> Any: ...

	
class ICategoryRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CategoryEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CategoryEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CategoryEntity | None: ...
	
	@abstractmethod
	def save(self, category: CategoryEntity) -> CategoryEntity: ...

	@abstractmethod
	def update(self, id: int, category: CategoryEntity) -> CategoryEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CategoryEntity: ...


class ICategoryService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CategoryEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CategoryEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CategoryEntity: ...

	@abstractmethod
	def save(self, validated: CategoryEntity) -> CategoryEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CategoryEntity
	) -> CategoryEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CategoryEntity: ...