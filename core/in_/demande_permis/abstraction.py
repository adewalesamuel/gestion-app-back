from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.demande_permis import DemandePermis
from .entity import DemandePermisEntity

class IDemandePermisFactory(ABC):
	@abstractmethod
	def entity_to_model(self, demande_permis: DemandePermisEntity) -> DemandePermis: ...
	
	@abstractmethod
	def model_to_entity(self, model: DemandePermis) -> DemandePermisEntity: ...

	
class IDemandePermisValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DemandePermisEntity: ...


class IDemandePermisSerializer(ABC):
	@abstractmethod
	def serialize(self, demande_permis: DemandePermisEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, demande_permiss: List[DemandePermisEntity]
	) -> Any: ...

	
class IDemandePermisRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DemandePermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandePermisEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DemandePermisEntity | None: ...
	
	@abstractmethod
	def save(self, demande_permis: DemandePermisEntity) -> DemandePermisEntity: ...

	@abstractmethod
	def update(self, id: int, demande_permis: DemandePermisEntity) -> DemandePermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandePermisEntity: ...


class IDemandePermisService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DemandePermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandePermisEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DemandePermisEntity: ...

	@abstractmethod
	def save(self, validated: DemandePermisEntity) -> DemandePermisEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DemandePermisEntity
	) -> DemandePermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandePermisEntity: ...