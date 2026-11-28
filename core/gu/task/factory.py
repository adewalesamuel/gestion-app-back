import dateutil
from datetime import datetime

from ....models.gu.task import Task
from .abstraction import ITaskFactory
from .entity import TaskEntity

class TaskFactory(ITaskFactory):
	def __int__(self):
		pass

	def entity_to_model(self, task: TaskEntity) -> Task:
		return Task(
			id=task.id,
			task_id=task.task_id,
			name=task.name,
			created_at=self.parse_str_to_date(task.created_at),
			updated_at=self.parse_str_to_date(task.updated_at),
			deleted_at=self.parse_str_to_date(task.deleted_at),
		)

	def model_to_entity(self, model: Task) -> TaskEntity:
		return TaskEntity(
			id=model.id,
			task_id=model.task_id,
			name=model.name,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None