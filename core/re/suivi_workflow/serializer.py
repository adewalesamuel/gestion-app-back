from typing import Any, List

from ....schemas.re.suivi_workflow import SuiviWorkflowSchema
from .abstraction import ISuiviWorkflowFactory, ISuiviWorkflowSerializer
from .entity import SuiviWorkflowEntity

class SuiviWorkflowSerializer(ISuiviWorkflowSerializer):
	def __init__(self, factory: ISuiviWorkflowFactory):
		self.schema = SuiviWorkflowSchema
		self.factory = factory

	def serialize(self, suivi_workflow: SuiviWorkflowEntity):
		model = self.factory.entity_to_model(suivi_workflow)
		return self.schema().dump(model)

	def serialize_many(
		self, suivi_workflows: List[SuiviWorkflowEntity]
	) -> Any:
		model_list = map(
			lambda suivi_workflow: self.factory.entity_to_model(suivi_workflow),
			suivi_workflows
		)
		return self.schema(many=True).dump(list(model_list))