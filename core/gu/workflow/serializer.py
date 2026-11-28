from typing import Any, List

from ....schemas.gu.workflow import WorkflowSchema
from .abstraction import IWorkflowFactory, IWorkflowSerializer
from .entity import WorkflowEntity

class WorkflowSerializer(IWorkflowSerializer):
	def __init__(self, factory: IWorkflowFactory):
		self.schema = WorkflowSchema
		self.factory = factory

	def serialize(self, workflow: WorkflowEntity):
		model = self.factory.entity_to_model(workflow)
		return self.schema().dump(model)

	def serialize_many(
		self, workflows: List[WorkflowEntity]
	) -> Any:
		model_list = map(
			lambda workflow: self.factory.entity_to_model(workflow),
			workflows
		)
		return self.schema(many=True).dump(list(model_list))