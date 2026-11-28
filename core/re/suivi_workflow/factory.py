import dateutil
from datetime import datetime

from ....models.re.suivi_workflow import SuiviWorkflow
from .abstraction import ISuiviWorkflowFactory
from .entity import SuiviWorkflowEntity

class SuiviWorkflowFactory(ISuiviWorkflowFactory):
	def __int__(self):
		pass

	def entity_to_model(self, suivi_workflow: SuiviWorkflowEntity) -> SuiviWorkflow:
		return SuiviWorkflow(
			id=suivi_workflow.id,
			ordre_recette_id=suivi_workflow.ordre_recette_id,
			etape_actuelle=suivi_workflow.etape_actuelle,
			responsable_actuelle=suivi_workflow.responsable_actuelle,
			date_etape=suivi_workflow.date_etape,
			statut=suivi_workflow.statut,
			created_at=self.parse_str_to_date(suivi_workflow.created_at),
			updated_at=self.parse_str_to_date(suivi_workflow.updated_at),
			deleted_at=self.parse_str_to_date(suivi_workflow.deleted_at),
		)

	def model_to_entity(self, model: SuiviWorkflow) -> SuiviWorkflowEntity:
		return SuiviWorkflowEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			etape_actuelle=model.etape_actuelle,
			responsable_actuelle=model.responsable_actuelle,
			date_etape=model.date_etape,
			statut=model.statut,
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