from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.reclamation import Reclamation
from .entity import ReclamationEntity

class IReclamationFactory(ABC):
	@abstractmethod
	def entity_to_model(self, reclamation: ReclamationEntity) -> Reclamation: ...
	
	@abstractmethod
	def model_to_entity(self, model: Reclamation) -> ReclamationEntity: ...

	
class IReclamationValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ReclamationEntity: ...


class IReclamationSerializer(ABC):
	@abstractmethod
	def serialize(self, reclamation: ReclamationEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, reclamations: List[ReclamationEntity]
	) -> Any: ...

	
class IReclamationRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ReclamationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReclamationEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ReclamationEntity | None: ...
	
	@abstractmethod
	def save(self, reclamation: ReclamationEntity) -> ReclamationEntity: ...

	@abstractmethod
	def update(self, id: int, reclamation: ReclamationEntity) -> ReclamationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ReclamationEntity: ...


class IReclamationService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ReclamationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReclamationEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ReclamationEntity: ...

	@abstractmethod
	def save(self, validated: ReclamationEntity) -> ReclamationEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ReclamationEntity
	) -> ReclamationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ReclamationEntity: ...