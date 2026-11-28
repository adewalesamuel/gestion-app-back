from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.step import Step
from .entity import StepEntity

class IStepFactory(ABC):
	@abstractmethod
	def entity_to_model(self, step: StepEntity) -> Step: ...
	
	@abstractmethod
	def model_to_entity(self, model: Step) -> StepEntity: ...

	
class IStepValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> StepEntity: ...


class IStepSerializer(ABC):
	@abstractmethod
	def serialize(self, step: StepEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, steps: List[StepEntity]
	) -> Any: ...

	
class IStepRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[StepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[StepEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> StepEntity | None: ...
	
	@abstractmethod
	def save(self, step: StepEntity) -> StepEntity: ...

	@abstractmethod
	def update(self, id: int, step: StepEntity) -> StepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> StepEntity: ...


class IStepService(ABC):
	@abstractmethod
	def get_all(self,) -> List[StepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[StepEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> StepEntity: ...

	@abstractmethod
	def save(self, validated: StepEntity) -> StepEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: StepEntity
	) -> StepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> StepEntity: ...