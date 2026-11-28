from typing import Any

from ....schemas.in_.visite import VisiteSchema
from .abstraction import IVisiteValidator
from .entity import VisiteEntity

class VisiteValidator(IVisiteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = VisiteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> VisiteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		visite = VisiteEntity(
			id=None,
			demande_visite_id=data_to_dict.get('demande_visite_id', None),
			navire_id=data_to_dict.get('navire_id', None),
			date_visite=data_to_dict.get('date_visite', None),
			statut=data_to_dict.get('statut', None),
			motif=data_to_dict.get('motif', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return visite