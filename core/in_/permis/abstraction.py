from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.permis import Permis
from .entity import PermisEntity

class IPermisFactory(ABC):
	@abstractmethod
	def entity_to_model(self, permis: PermisEntity) -> Permis: ...
	
	@abstractmethod
	def model_to_entity(self, model: Permis) -> PermisEntity: ...

	
class IPermisValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PermisEntity: ...


class IPermisSerializer(ABC):
	@abstractmethod
	def serialize(self, permis: PermisEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, permiss: List[PermisEntity]
	) -> Any: ...

	
class IPermisRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermisEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PermisEntity | None: ...
	
	@abstractmethod
	def save(self, permis: PermisEntity) -> PermisEntity: ...

	@abstractmethod
	def update(self, id: int, permis: PermisEntity) -> PermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PermisEntity: ...


class IPermisService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermisEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PermisEntity: ...

	@abstractmethod
	def save(self, validated: PermisEntity) -> PermisEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PermisEntity
	) -> PermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PermisEntity: ...