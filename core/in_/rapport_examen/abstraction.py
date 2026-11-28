from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.rapport_examen import RapportExamen
from .entity import RapportExamenEntity

class IRapportExamenFactory(ABC):
	@abstractmethod
	def entity_to_model(self, rapport_examen: RapportExamenEntity) -> RapportExamen: ...
	
	@abstractmethod
	def model_to_entity(self, model: RapportExamen) -> RapportExamenEntity: ...

	
class IRapportExamenValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> RapportExamenEntity: ...


class IRapportExamenSerializer(ABC):
	@abstractmethod
	def serialize(self, rapport_examen: RapportExamenEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, rapport_examens: List[RapportExamenEntity]
	) -> Any: ...

	
class IRapportExamenRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[RapportExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportExamenEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> RapportExamenEntity | None: ...
	
	@abstractmethod
	def save(self, rapport_examen: RapportExamenEntity) -> RapportExamenEntity: ...

	@abstractmethod
	def update(self, id: int, rapport_examen: RapportExamenEntity) -> RapportExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportExamenEntity: ...


class IRapportExamenService(ABC):
	@abstractmethod
	def get_all(self,) -> List[RapportExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportExamenEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> RapportExamenEntity: ...

	@abstractmethod
	def save(self, validated: RapportExamenEntity) -> RapportExamenEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: RapportExamenEntity
	) -> RapportExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportExamenEntity: ...