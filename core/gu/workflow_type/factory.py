import dateutil
from datetime import datetime

from ....models.gu.workflow_type import WorkflowType
from .abstraction import IWorkflowTypeFactory
from .entity import WorkflowTypeEntity

class WorkflowTypeFactory(IWorkflowTypeFactory):
	def __int__(self):
		pass

	def entity_to_model(self, workflow_type: WorkflowTypeEntity) -> WorkflowType:
		return WorkflowType(
			id=workflow_type.id,
			name=workflow_type.name,
			code=workflow_type.code,
			created_at=self.parse_str_to_date(workflow_type.created_at),
			updated_at=self.parse_str_to_date(workflow_type.updated_at),
			deleted_at=self.parse_str_to_date(workflow_type.deleted_at),
		)

	def model_to_entity(self, model: WorkflowType) -> WorkflowTypeEntity:
		return WorkflowTypeEntity(
			id=model.id,
			name=model.name,
			code=model.code,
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