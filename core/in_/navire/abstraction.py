from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.navire import Navire
from .entity import NavireEntity

class INavireFactory(ABC):
	@abstractmethod
	def entity_to_model(self, navire: NavireEntity) -> Navire: ...
	
	@abstractmethod
	def model_to_entity(self, model: Navire) -> NavireEntity: ...

	
class INavireValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> NavireEntity: ...


class INavireSerializer(ABC):
	@abstractmethod
	def serialize(self, navire: NavireEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, navires: List[NavireEntity]
	) -> Any: ...

	
class INavireRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[NavireEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavireEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> NavireEntity | None: ...
	
	@abstractmethod
	def save(self, navire: NavireEntity) -> NavireEntity: ...

	@abstractmethod
	def update(self, id: int, navire: NavireEntity) -> NavireEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NavireEntity: ...


class INavireService(ABC):
	@abstractmethod
	def get_all(self,) -> List[NavireEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavireEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> NavireEntity: ...

	@abstractmethod
	def save(self, validated: NavireEntity) -> NavireEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: NavireEntity
	) -> NavireEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NavireEntity: ...