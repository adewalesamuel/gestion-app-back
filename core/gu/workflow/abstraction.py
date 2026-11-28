from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.workflow import Workflow
from .entity import WorkflowEntity

class IWorkflowFactory(ABC):
	@abstractmethod
	def entity_to_model(self, workflow: WorkflowEntity) -> Workflow: ...
	
	@abstractmethod
	def model_to_entity(self, model: Workflow) -> WorkflowEntity: ...

	
class IWorkflowValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> WorkflowEntity: ...


class IWorkflowSerializer(ABC):
	@abstractmethod
	def serialize(self, workflow: WorkflowEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, workflows: List[WorkflowEntity]
	) -> Any: ...

	
class IWorkflowRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[WorkflowEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> WorkflowEntity | None: ...
	
	@abstractmethod
	def save(self, workflow: WorkflowEntity) -> WorkflowEntity: ...

	@abstractmethod
	def update(self, id: int, workflow: WorkflowEntity) -> WorkflowEntity: ...

	@abstractmethod
	def delete(self, id: int) -> WorkflowEntity: ...


class IWorkflowService(ABC):
	@abstractmethod
	def get_all(self,) -> List[WorkflowEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> WorkflowEntity: ...

	@abstractmethod
	def save(self, validated: WorkflowEntity) -> WorkflowEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: WorkflowEntity
	) -> WorkflowEntity: ...

	@abstractmethod
	def delete(self, id: int) -> WorkflowEntity: ...