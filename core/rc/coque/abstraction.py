from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.coque import Coque
from .entity import CoqueEntity

class ICoqueFactory(ABC):
	@abstractmethod
	def entity_to_model(self, coque: CoqueEntity) -> Coque: ...
	
	@abstractmethod
	def model_to_entity(self, model: Coque) -> CoqueEntity: ...

	
class ICoqueValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CoqueEntity: ...


class ICoqueSerializer(ABC):
	@abstractmethod
	def serialize(self, coque: CoqueEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, coques: List[CoqueEntity]
	) -> Any: ...

	
class ICoqueRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CoqueEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CoqueEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CoqueEntity | None: ...
	
	@abstractmethod
	def save(self, coque: CoqueEntity) -> CoqueEntity: ...

	@abstractmethod
	def update(self, id: int, coque: CoqueEntity) -> CoqueEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CoqueEntity: ...


class ICoqueService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CoqueEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CoqueEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CoqueEntity: ...

	@abstractmethod
	def save(self, validated: CoqueEntity) -> CoqueEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CoqueEntity
	) -> CoqueEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CoqueEntity: ...