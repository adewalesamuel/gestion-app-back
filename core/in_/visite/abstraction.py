from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.visite import Visite
from .entity import VisiteEntity

class IVisiteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, visite: VisiteEntity) -> Visite: ...
	
	@abstractmethod
	def model_to_entity(self, model: Visite) -> VisiteEntity: ...

	
class IVisiteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> VisiteEntity: ...


class IVisiteSerializer(ABC):
	@abstractmethod
	def serialize(self, visite: VisiteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, visites: List[VisiteEntity]
	) -> Any: ...

	
class IVisiteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[VisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[VisiteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> VisiteEntity | None: ...
	
	@abstractmethod
	def save(self, visite: VisiteEntity) -> VisiteEntity: ...

	@abstractmethod
	def update(self, id: int, visite: VisiteEntity) -> VisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> VisiteEntity: ...


class IVisiteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[VisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[VisiteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> VisiteEntity: ...

	@abstractmethod
	def save(self, validated: VisiteEntity) -> VisiteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: VisiteEntity
	) -> VisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> VisiteEntity: ...