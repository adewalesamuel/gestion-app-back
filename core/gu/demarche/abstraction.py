from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.demarche import Demarche
from .entity import DemarcheEntity

class IDemarcheFactory(ABC):
	@abstractmethod
	def entity_to_model(self, demarche: DemarcheEntity) -> Demarche: ...
	
	@abstractmethod
	def model_to_entity(self, model: Demarche) -> DemarcheEntity: ...

	
class IDemarcheValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DemarcheEntity: ...


class IDemarcheSerializer(ABC):
	@abstractmethod
	def serialize(self, demarche: DemarcheEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, demarches: List[DemarcheEntity]
	) -> Any: ...

	
class IDemarcheRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DemarcheEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemarcheEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DemarcheEntity | None: ...
	
	@abstractmethod
	def save(self, demarche: DemarcheEntity) -> DemarcheEntity: ...

	@abstractmethod
	def update(self, id: int, demarche: DemarcheEntity) -> DemarcheEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemarcheEntity: ...


class IDemarcheService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DemarcheEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemarcheEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DemarcheEntity: ...

	@abstractmethod
	def save(self, validated: DemarcheEntity) -> DemarcheEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DemarcheEntity
	) -> DemarcheEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemarcheEntity: ...