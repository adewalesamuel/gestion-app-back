import dateutil
from datetime import datetime

from ....models.gu.workflow import Workflow
from .abstraction import IWorkflowFactory
from .entity import WorkflowEntity

class WorkflowFactory(IWorkflowFactory):
	def __int__(self):
		pass

	def entity_to_model(self, workflow: WorkflowEntity) -> Workflow:
		return Workflow(
			id=workflow.id,
			workflow_type_id=workflow.workflow_type_id,
			name=workflow.name,
			applicationowner=workflow.applicationowner,
			version=workflow.version,
			isactive=workflow.isactive,
			created_at=self.parse_str_to_date(workflow.created_at),
			updated_at=self.parse_str_to_date(workflow.updated_at),
			deleted_at=self.parse_str_to_date(workflow.deleted_at),
		)

	def model_to_entity(self, model: Workflow) -> WorkflowEntity:
		return WorkflowEntity(
			id=model.id,
			workflow_type_id=model.workflow_type_id,
			name=model.name,
			applicationowner=model.applicationowner,
			version=model.version,
			isactive=model.isactive,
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