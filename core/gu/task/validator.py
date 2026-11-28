from typing import Any

from ....schemas.gu.task import TaskSchema
from .abstraction import ITaskValidator
from .entity import TaskEntity

class TaskValidator(ITaskValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = TaskSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> TaskEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		task = TaskEntity(
			id=None,
			task_id=data_to_dict.get('task_id', None),
			name=data_to_dict.get('name', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return task