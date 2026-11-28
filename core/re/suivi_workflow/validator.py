from typing import Any

from ....schemas.re.suivi_workflow import SuiviWorkflowSchema
from .abstraction import ISuiviWorkflowValidator
from .entity import SuiviWorkflowEntity

class SuiviWorkflowValidator(ISuiviWorkflowValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = SuiviWorkflowSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> SuiviWorkflowEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		suivi_workflow = SuiviWorkflowEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			etape_actuelle=data_to_dict.get('etape_actuelle', None),
			responsable_actuelle=data_to_dict.get('responsable_actuelle', None),
			date_etape=data_to_dict.get('date_etape', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return suivi_workflow