from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.examen import Examen
from .entity import ExamenEntity

class IExamenFactory(ABC):
	@abstractmethod
	def entity_to_model(self, examen: ExamenEntity) -> Examen: ...
	
	@abstractmethod
	def model_to_entity(self, model: Examen) -> ExamenEntity: ...

	
class IExamenValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ExamenEntity: ...


class IExamenSerializer(ABC):
	@abstractmethod
	def serialize(self, examen: ExamenEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, examens: List[ExamenEntity]
	) -> Any: ...

	
class IExamenRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ExamenEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ExamenEntity | None: ...
	
	@abstractmethod
	def save(self, examen: ExamenEntity) -> ExamenEntity: ...

	@abstractmethod
	def update(self, id: int, examen: ExamenEntity) -> ExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ExamenEntity: ...


class IExamenService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ExamenEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ExamenEntity: ...

	@abstractmethod
	def save(self, validated: ExamenEntity) -> ExamenEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ExamenEntity
	) -> ExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ExamenEntity: ...