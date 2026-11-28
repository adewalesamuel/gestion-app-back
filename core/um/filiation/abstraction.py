from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.filiation import Filiation
from .entity import FiliationEntity

class IFiliationFactory(ABC):
	@abstractmethod
	def entity_to_model(self, filiation: FiliationEntity) -> Filiation: ...
	
	@abstractmethod
	def model_to_entity(self, model: Filiation) -> FiliationEntity: ...

	
class IFiliationValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> FiliationEntity: ...


class IFiliationSerializer(ABC):
	@abstractmethod
	def serialize(self, filiation: FiliationEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, filiations: List[FiliationEntity]
	) -> Any: ...

	
class IFiliationRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[FiliationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FiliationEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> FiliationEntity | None: ...
	
	@abstractmethod
	def save(self, filiation: FiliationEntity) -> FiliationEntity: ...

	@abstractmethod
	def update(self, id: int, filiation: FiliationEntity) -> FiliationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> FiliationEntity: ...


class IFiliationService(ABC):
	@abstractmethod
	def get_all(self,) -> List[FiliationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FiliationEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> FiliationEntity: ...

	@abstractmethod
	def save(self, validated: FiliationEntity) -> FiliationEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: FiliationEntity
	) -> FiliationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> FiliationEntity: ...