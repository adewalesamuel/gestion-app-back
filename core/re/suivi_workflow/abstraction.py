from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.suivi_workflow import SuiviWorkflow
from .entity import SuiviWorkflowEntity

class ISuiviWorkflowFactory(ABC):
	@abstractmethod
	def entity_to_model(self, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflow: ...
	
	@abstractmethod
	def model_to_entity(self, model: SuiviWorkflow) -> SuiviWorkflowEntity: ...

	
class ISuiviWorkflowValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> SuiviWorkflowEntity: ...


class ISuiviWorkflowSerializer(ABC):
	@abstractmethod
	def serialize(self, suivi_workflow: SuiviWorkflowEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, suivi_workflows: List[SuiviWorkflowEntity]
	) -> Any: ...

	
class ISuiviWorkflowRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[SuiviWorkflowEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SuiviWorkflowEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> SuiviWorkflowEntity | None: ...
	
	@abstractmethod
	def save(self, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflowEntity: ...

	@abstractmethod
	def update(self, id: int, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflowEntity: ...

	@abstractmethod
	def delete(self, id: int) -> SuiviWorkflowEntity: ...


class ISuiviWorkflowService(ABC):
	@abstractmethod
	def get_all(self,) -> List[SuiviWorkflowEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[SuiviWorkflowEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> SuiviWorkflowEntity: ...

	@abstractmethod
	def save(self, validated: SuiviWorkflowEntity) -> SuiviWorkflowEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: SuiviWorkflowEntity
	) -> SuiviWorkflowEntity: ...

	@abstractmethod
	def delete(self, id: int) -> SuiviWorkflowEntity: ...