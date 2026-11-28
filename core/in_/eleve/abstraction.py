from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.eleve import Eleve
from .entity import EleveEntity

class IEleveFactory(ABC):
	@abstractmethod
	def entity_to_model(self, eleve: EleveEntity) -> Eleve: ...
	
	@abstractmethod
	def model_to_entity(self, model: Eleve) -> EleveEntity: ...

	
class IEleveValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> EleveEntity: ...


class IEleveSerializer(ABC):
	@abstractmethod
	def serialize(self, eleve: EleveEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, eleves: List[EleveEntity]
	) -> Any: ...

	
class IEleveRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[EleveEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EleveEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> EleveEntity | None: ...
	
	@abstractmethod
	def save(self, eleve: EleveEntity) -> EleveEntity: ...

	@abstractmethod
	def update(self, id: int, eleve: EleveEntity) -> EleveEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EleveEntity: ...


class IEleveService(ABC):
	@abstractmethod
	def get_all(self,) -> List[EleveEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EleveEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> EleveEntity: ...

	@abstractmethod
	def save(self, validated: EleveEntity) -> EleveEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: EleveEntity
	) -> EleveEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EleveEntity: ...