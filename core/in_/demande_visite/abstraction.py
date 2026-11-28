from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.demande_visite import DemandeVisite
from .entity import DemandeVisiteEntity

class IDemandeVisiteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, demande_visite: DemandeVisiteEntity) -> DemandeVisite: ...
	
	@abstractmethod
	def model_to_entity(self, model: DemandeVisite) -> DemandeVisiteEntity: ...

	
class IDemandeVisiteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DemandeVisiteEntity: ...


class IDemandeVisiteSerializer(ABC):
	@abstractmethod
	def serialize(self, demande_visite: DemandeVisiteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, demande_visites: List[DemandeVisiteEntity]
	) -> Any: ...

	
class IDemandeVisiteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DemandeVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeVisiteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DemandeVisiteEntity | None: ...
	
	@abstractmethod
	def save(self, demande_visite: DemandeVisiteEntity) -> DemandeVisiteEntity: ...

	@abstractmethod
	def update(self, id: int, demande_visite: DemandeVisiteEntity) -> DemandeVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeVisiteEntity: ...


class IDemandeVisiteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DemandeVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeVisiteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DemandeVisiteEntity: ...

	@abstractmethod
	def save(self, validated: DemandeVisiteEntity) -> DemandeVisiteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DemandeVisiteEntity
	) -> DemandeVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeVisiteEntity: ...