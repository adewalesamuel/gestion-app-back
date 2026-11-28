from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.actif import Actif
from .entity import ActifEntity

class IActifFactory(ABC):
	@abstractmethod
	def entity_to_model(self, actif: ActifEntity) -> Actif: ...
	
	@abstractmethod
	def model_to_entity(self, model: Actif) -> ActifEntity: ...

	
class IActifValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ActifEntity: ...


class IActifSerializer(ABC):
	@abstractmethod
	def serialize(self, actif: ActifEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, actifs: List[ActifEntity]
	) -> Any: ...

	
class IActifRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ActifEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ActifEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ActifEntity | None: ...
	
	@abstractmethod
	def save(self, actif: ActifEntity) -> ActifEntity: ...

	@abstractmethod
	def update(self, id: int, actif: ActifEntity) -> ActifEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ActifEntity: ...


class IActifService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ActifEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ActifEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ActifEntity: ...

	@abstractmethod
	def save(self, validated: ActifEntity) -> ActifEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ActifEntity
	) -> ActifEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ActifEntity: ...