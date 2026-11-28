from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.demandestep import DemandeStep
from .entity import DemandeStepEntity

class IDemandeStepFactory(ABC):
	@abstractmethod
	def entity_to_model(self, demandestep: DemandeStepEntity) -> DemandeStep: ...
	
	@abstractmethod
	def model_to_entity(self, model: DemandeStep) -> DemandeStepEntity: ...

	
class IDemandeStepValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DemandeStepEntity: ...


class IDemandeStepSerializer(ABC):
	@abstractmethod
	def serialize(self, demandestep: DemandeStepEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, demandesteps: List[DemandeStepEntity]
	) -> Any: ...

	
class IDemandeStepRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DemandeStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeStepEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DemandeStepEntity | None: ...
	
	@abstractmethod
	def save(self, demandestep: DemandeStepEntity) -> DemandeStepEntity: ...

	@abstractmethod
	def update(self, id: int, demandestep: DemandeStepEntity) -> DemandeStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeStepEntity: ...


class IDemandeStepService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DemandeStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeStepEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DemandeStepEntity: ...

	@abstractmethod
	def save(self, validated: DemandeStepEntity) -> DemandeStepEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DemandeStepEntity
	) -> DemandeStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeStepEntity: ...