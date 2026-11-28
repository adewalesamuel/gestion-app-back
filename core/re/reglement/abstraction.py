from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.reglement import Reglement
from .entity import ReglementEntity

class IReglementFactory(ABC):
	@abstractmethod
	def entity_to_model(self, reglement: ReglementEntity) -> Reglement: ...
	
	@abstractmethod
	def model_to_entity(self, model: Reglement) -> ReglementEntity: ...

	
class IReglementValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ReglementEntity: ...


class IReglementSerializer(ABC):
	@abstractmethod
	def serialize(self, reglement: ReglementEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, reglements: List[ReglementEntity]
	) -> Any: ...

	
class IReglementRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ReglementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReglementEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ReglementEntity | None: ...
	
	@abstractmethod
	def save(self, reglement: ReglementEntity) -> ReglementEntity: ...

	@abstractmethod
	def update(self, id: int, reglement: ReglementEntity) -> ReglementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ReglementEntity: ...


class IReglementService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ReglementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReglementEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ReglementEntity: ...

	@abstractmethod
	def save(self, validated: ReglementEntity) -> ReglementEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ReglementEntity
	) -> ReglementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ReglementEntity: ...