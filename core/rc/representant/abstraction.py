from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.representant import Representant
from .entity import RepresentantEntity

class IRepresentantFactory(ABC):
	@abstractmethod
	def entity_to_model(self, representant: RepresentantEntity) -> Representant: ...
	
	@abstractmethod
	def model_to_entity(self, model: Representant) -> RepresentantEntity: ...

	
class IRepresentantValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> RepresentantEntity: ...


class IRepresentantSerializer(ABC):
	@abstractmethod
	def serialize(self, representant: RepresentantEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, representants: List[RepresentantEntity]
	) -> Any: ...

	
class IRepresentantRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[RepresentantEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RepresentantEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> RepresentantEntity | None: ...
	
	@abstractmethod
	def save(self, representant: RepresentantEntity) -> RepresentantEntity: ...

	@abstractmethod
	def update(self, id: int, representant: RepresentantEntity) -> RepresentantEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RepresentantEntity: ...


class IRepresentantService(ABC):
	@abstractmethod
	def get_all(self,) -> List[RepresentantEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RepresentantEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> RepresentantEntity: ...

	@abstractmethod
	def save(self, validated: RepresentantEntity) -> RepresentantEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: RepresentantEntity
	) -> RepresentantEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RepresentantEntity: ...