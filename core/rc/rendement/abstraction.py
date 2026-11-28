from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.rendement import Rendement
from .entity import RendementEntity

class IRendementFactory(ABC):
	@abstractmethod
	def entity_to_model(self, rendement: RendementEntity) -> Rendement: ...
	
	@abstractmethod
	def model_to_entity(self, model: Rendement) -> RendementEntity: ...

	
class IRendementValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> RendementEntity: ...


class IRendementSerializer(ABC):
	@abstractmethod
	def serialize(self, rendement: RendementEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, rendements: List[RendementEntity]
	) -> Any: ...

	
class IRendementRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[RendementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RendementEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> RendementEntity | None: ...
	
	@abstractmethod
	def save(self, rendement: RendementEntity) -> RendementEntity: ...

	@abstractmethod
	def update(self, id: int, rendement: RendementEntity) -> RendementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RendementEntity: ...


class IRendementService(ABC):
	@abstractmethod
	def get_all(self,) -> List[RendementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RendementEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> RendementEntity: ...

	@abstractmethod
	def save(self, validated: RendementEntity) -> RendementEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: RendementEntity
	) -> RendementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RendementEntity: ...