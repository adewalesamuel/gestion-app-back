from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.validatorstep import ValidatorStep
from .entity import ValidatorStepEntity

class IValidatorStepFactory(ABC):
	@abstractmethod
	def entity_to_model(self, validatorstep: ValidatorStepEntity) -> ValidatorStep: ...
	
	@abstractmethod
	def model_to_entity(self, model: ValidatorStep) -> ValidatorStepEntity: ...

	
class IValidatorStepValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ValidatorStepEntity: ...


class IValidatorStepSerializer(ABC):
	@abstractmethod
	def serialize(self, validatorstep: ValidatorStepEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, validatorsteps: List[ValidatorStepEntity]
	) -> Any: ...

	
class IValidatorStepRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ValidatorStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ValidatorStepEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ValidatorStepEntity | None: ...
	
	@abstractmethod
	def save(self, validatorstep: ValidatorStepEntity) -> ValidatorStepEntity: ...

	@abstractmethod
	def update(self, id: int, validatorstep: ValidatorStepEntity) -> ValidatorStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ValidatorStepEntity: ...


class IValidatorStepService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ValidatorStepEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ValidatorStepEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ValidatorStepEntity: ...

	@abstractmethod
	def save(self, validated: ValidatorStepEntity) -> ValidatorStepEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ValidatorStepEntity
	) -> ValidatorStepEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ValidatorStepEntity: ...