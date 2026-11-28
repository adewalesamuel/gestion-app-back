from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.condition_validation_step import ConditionValidationStep
from .entity import ConditionValidationStepEntity

class IConditionValidationStepFactory(ABC):
	@abstractmethod
	def entity_to_model(self, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStep: ...
	
	@abstractmethod
	def model_to_entity(self, model: ConditionValidationStep) -> ConditionValidationStepEntity: ...

	
class IConditionValidationStepValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ConditionValidationStepEntity: ...


class IConditionValidationStepSerializer(ABC):
	@abstractmethod
	def serialize(self, condition_validation_step: ConditionValidationStepEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, condition_validation_steps: List[ConditionValidationStepEntity]
	) -> Any: ...

	
class IConditionValidationStepRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ConditionValidationStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConditionValidationStepEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ConditionValidationStepEntity | None: ...
	
	@abstractmethod
	def save(self, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStepEntity: ...

	@abstractmethod
	def update(self, id: int, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ConditionValidationStepEntity: ...


class IConditionValidationStepService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ConditionValidationStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConditionValidationStepEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ConditionValidationStepEntity: ...

	@abstractmethod
	def save(self, validated: ConditionValidationStepEntity) -> ConditionValidationStepEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ConditionValidationStepEntity
	) -> ConditionValidationStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ConditionValidationStepEntity: ...