from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.workflow_type import WorkflowType
from .entity import WorkflowTypeEntity

class IWorkflowTypeFactory(ABC):
	@abstractmethod
	def entity_to_model(self, workflow_type: WorkflowTypeEntity) -> WorkflowType: ...
	
	@abstractmethod
	def model_to_entity(self, model: WorkflowType) -> WorkflowTypeEntity: ...

	
class IWorkflowTypeValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> WorkflowTypeEntity: ...


class IWorkflowTypeSerializer(ABC):
	@abstractmethod
	def serialize(self, workflow_type: WorkflowTypeEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, workflow_types: List[WorkflowTypeEntity]
	) -> Any: ...

	
class IWorkflowTypeRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[WorkflowTypeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowTypeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> WorkflowTypeEntity | None: ...
	
	@abstractmethod
	def save(self, workflow_type: WorkflowTypeEntity) -> WorkflowTypeEntity: ...

	@abstractmethod
	def update(self, id: int, workflow_type: WorkflowTypeEntity) -> WorkflowTypeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> WorkflowTypeEntity: ...


class IWorkflowTypeService(ABC):
	@abstractmethod
	def get_all(self,) -> List[WorkflowTypeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowTypeEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> WorkflowTypeEntity: ...

	@abstractmethod
	def save(self, validated: WorkflowTypeEntity) -> WorkflowTypeEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: WorkflowTypeEntity
	) -> WorkflowTypeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> WorkflowTypeEntity: ...