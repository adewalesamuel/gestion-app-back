from typing import Any

from ....schemas.gu.workflow import WorkflowSchema
from .abstraction import IWorkflowValidator
from .entity import WorkflowEntity

class WorkflowValidator(IWorkflowValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = WorkflowSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> WorkflowEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		workflow = WorkflowEntity(
			id=None,
			workflow_type_id=data_to_dict.get('workflow_type_id', None),
			name=data_to_dict.get('name', None),
			applicationowner=data_to_dict.get('applicationowner', None),
			version=data_to_dict.get('version', None),
			isactive=data_to_dict.get('isactive', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return workflow