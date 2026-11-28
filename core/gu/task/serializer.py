from typing import Any, List

from ....schemas.gu.task import TaskSchema
from .abstraction import ITaskFactory, ITaskSerializer
from .entity import TaskEntity

class TaskSerializer(ITaskSerializer):
	def __init__(self, factory: ITaskFactory):
		self.schema = TaskSchema
		self.factory = factory

	def serialize(self, task: TaskEntity):
		model = self.factory.entity_to_model(task)
		return self.schema().dump(model)

	def serialize_many(
		self, tasks: List[TaskEntity]
	) -> Any:
		model_list = map(
			lambda task: self.factory.entity_to_model(task),
			tasks
		)
		return self.schema(many=True).dump(list(model_list))