from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.engin import Engin
from .entity import EnginEntity

class IEnginFactory(ABC):
	@abstractmethod
	def entity_to_model(self, engin: EnginEntity) -> Engin: ...
	
	@abstractmethod
	def model_to_entity(self, model: Engin) -> EnginEntity: ...

	
class IEnginValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> EnginEntity: ...


class IEnginSerializer(ABC):
	@abstractmethod
	def serialize(self, engin: EnginEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, engins: List[EnginEntity]
	) -> Any: ...

	
class IEnginRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[EnginEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EnginEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> EnginEntity | None: ...
	
	@abstractmethod
	def save(self, engin: EnginEntity) -> EnginEntity: ...

	@abstractmethod
	def update(self, id: int, engin: EnginEntity) -> EnginEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EnginEntity: ...


class IEnginService(ABC):
	@abstractmethod
	def get_all(self,) -> List[EnginEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EnginEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> EnginEntity: ...

	@abstractmethod
	def save(self, validated: EnginEntity) -> EnginEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: EnginEntity
	) -> EnginEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EnginEntity: ...