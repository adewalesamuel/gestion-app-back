from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.caracteristiques import Caracteristiques
from .entity import CaracteristiquesEntity

class ICaracteristiquesFactory(ABC):
	@abstractmethod
	def entity_to_model(self, caracteristiques: CaracteristiquesEntity) -> Caracteristiques: ...
	
	@abstractmethod
	def model_to_entity(self, model: Caracteristiques) -> CaracteristiquesEntity: ...

	
class ICaracteristiquesValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CaracteristiquesEntity: ...


class ICaracteristiquesSerializer(ABC):
	@abstractmethod
	def serialize(self, caracteristiques: CaracteristiquesEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, caracteristiquess: List[CaracteristiquesEntity]
	) -> Any: ...

	
class ICaracteristiquesRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CaracteristiquesEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CaracteristiquesEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CaracteristiquesEntity | None: ...
	
	@abstractmethod
	def save(self, caracteristiques: CaracteristiquesEntity) -> CaracteristiquesEntity: ...

	@abstractmethod
	def update(self, id: int, caracteristiques: CaracteristiquesEntity) -> CaracteristiquesEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CaracteristiquesEntity: ...


class ICaracteristiquesService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CaracteristiquesEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CaracteristiquesEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CaracteristiquesEntity: ...

	@abstractmethod
	def save(self, validated: CaracteristiquesEntity) -> CaracteristiquesEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CaracteristiquesEntity
	) -> CaracteristiquesEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CaracteristiquesEntity: ...