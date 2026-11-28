from typing import Any

from ....schemas.in_.demande_permis import DemandePermisSchema
from .abstraction import IDemandePermisValidator
from .entity import DemandePermisEntity

class DemandePermisValidator(IDemandePermisValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DemandePermisSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DemandePermisEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		demande_permis = DemandePermisEntity(
			id=None,
			client_id=data_to_dict.get('client_id', None),
			date_demande=data_to_dict.get('date_demande', None),
			statut=data_to_dict.get('statut', None),
			motif=data_to_dict.get('motif', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return demande_permis