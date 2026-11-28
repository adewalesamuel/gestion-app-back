from typing import Any

from ....schemas.in_.dossier_permis import DossierPermisSchema
from .abstraction import IDossierPermisValidator
from .entity import DossierPermisEntity

class DossierPermisValidator(IDossierPermisValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DossierPermisSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DossierPermisEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		dossier_permis = DossierPermisEntity(
			id=None,
			demande_permis_id=data_to_dict.get('demande_permis_id', None),
			eleve_id=data_to_dict.get('eleve_id', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return dossier_permis