from typing import Any

from ....schemas.gu.workflow_type import WorkflowTypeSchema
from .abstraction import IWorkflowTypeValidator
from .entity import WorkflowTypeEntity

class WorkflowTypeValidator(IWorkflowTypeValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = WorkflowTypeSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> WorkflowTypeEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		workflow_type = WorkflowTypeEntity(
			id=None,
			name=data_to_dict.get('name', None),
			code=data_to_dict.get('code', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return workflow_type