from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.affectation_examen import AffectationExamen
from .entity import AffectationExamenEntity

class IAffectationExamenFactory(ABC):
	@abstractmethod
	def entity_to_model(self, affectation_examen: AffectationExamenEntity) -> AffectationExamen: ...
	
	@abstractmethod
	def model_to_entity(self, model: AffectationExamen) -> AffectationExamenEntity: ...

	
class IAffectationExamenValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AffectationExamenEntity: ...


class IAffectationExamenSerializer(ABC):
	@abstractmethod
	def serialize(self, affectation_examen: AffectationExamenEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, affectation_examens: List[AffectationExamenEntity]
	) -> Any: ...

	
class IAffectationExamenRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AffectationExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationExamenEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AffectationExamenEntity | None: ...
	
	@abstractmethod
	def save(self, affectation_examen: AffectationExamenEntity) -> AffectationExamenEntity: ...

	@abstractmethod
	def update(self, id: int, affectation_examen: AffectationExamenEntity) -> AffectationExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationExamenEntity: ...


class IAffectationExamenService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AffectationExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationExamenEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AffectationExamenEntity: ...

	@abstractmethod
	def save(self, validated: AffectationExamenEntity) -> AffectationExamenEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AffectationExamenEntity
	) -> AffectationExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationExamenEntity: ...