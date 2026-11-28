from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.task import Task
from .entity import TaskEntity

class ITaskFactory(ABC):
	@abstractmethod
	def entity_to_model(self, task: TaskEntity) -> Task: ...
	
	@abstractmethod
	def model_to_entity(self, model: Task) -> TaskEntity: ...

	
class ITaskValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> TaskEntity: ...


class ITaskSerializer(ABC):
	@abstractmethod
	def serialize(self, task: TaskEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, tasks: List[TaskEntity]
	) -> Any: ...

	
class ITaskRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[TaskEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[TaskEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> TaskEntity | None: ...
	
	@abstractmethod
	def save(self, task: TaskEntity) -> TaskEntity: ...

	@abstractmethod
	def update(self, id: int, task: TaskEntity) -> TaskEntity: ...

	@abstractmethod
	def delete(self, id: int) -> TaskEntity: ...


class ITaskService(ABC):
	@abstractmethod
	def get_all(self,) -> List[TaskEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[TaskEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> TaskEntity: ...

	@abstractmethod
	def save(self, validated: TaskEntity) -> TaskEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: TaskEntity
	) -> TaskEntity: ...

	@abstractmethod
	def delete(self, id: int) -> TaskEntity: ...