from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.non_conformite import NonConformite
from .entity import NonConformiteEntity

class INonConformiteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, non_conformite: NonConformiteEntity) -> NonConformite: ...
	
	@abstractmethod
	def model_to_entity(self, model: NonConformite) -> NonConformiteEntity: ...

	
class INonConformiteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> NonConformiteEntity: ...


class INonConformiteSerializer(ABC):
	@abstractmethod
	def serialize(self, non_conformite: NonConformiteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, non_conformites: List[NonConformiteEntity]
	) -> Any: ...

	
class INonConformiteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[NonConformiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NonConformiteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> NonConformiteEntity | None: ...
	
	@abstractmethod
	def save(self, non_conformite: NonConformiteEntity) -> NonConformiteEntity: ...

	@abstractmethod
	def update(self, id: int, non_conformite: NonConformiteEntity) -> NonConformiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NonConformiteEntity: ...


class INonConformiteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[NonConformiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NonConformiteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> NonConformiteEntity: ...

	@abstractmethod
	def save(self, validated: NonConformiteEntity) -> NonConformiteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: NonConformiteEntity
	) -> NonConformiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NonConformiteEntity: ...