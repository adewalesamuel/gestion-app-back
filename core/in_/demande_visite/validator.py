from typing import Any

from ....schemas.in_.demande_visite import DemandeVisiteSchema
from .abstraction import IDemandeVisiteValidator
from .entity import DemandeVisiteEntity

class DemandeVisiteValidator(IDemandeVisiteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DemandeVisiteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DemandeVisiteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		demande_visite = DemandeVisiteEntity(
			id=None,
			client_id=data_to_dict.get('client_id', None),
			navire_id=data_to_dict.get('navire_id', None),
			date_demande=data_to_dict.get('date_demande', None),
			statut=data_to_dict.get('statut', None),
			motif=data_to_dict.get('motif', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return demande_visite