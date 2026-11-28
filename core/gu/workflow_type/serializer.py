from typing import Any, List

from ....schemas.gu.workflow_type import WorkflowTypeSchema
from .abstraction import IWorkflowTypeFactory, IWorkflowTypeSerializer
from .entity import WorkflowTypeEntity

class WorkflowTypeSerializer(IWorkflowTypeSerializer):
	def __init__(self, factory: IWorkflowTypeFactory):
		self.schema = WorkflowTypeSchema
		self.factory = factory

	def serialize(self, workflow_type: WorkflowTypeEntity):
		model = self.factory.entity_to_model(workflow_type)
		return self.schema().dump(model)

	def serialize_many(
		self, workflow_types: List[WorkflowTypeEntity]
	) -> Any:
		model_list = map(
			lambda workflow_type: self.factory.entity_to_model(workflow_type),
			workflow_types
		)
		return self.schema(many=True).dump(list(model_list))