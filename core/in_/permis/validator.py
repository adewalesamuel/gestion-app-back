from typing import Any

from ....schemas.in_.permis import PermisSchema
from .abstraction import IPermisValidator
from .entity import PermisEntity

class PermisValidator(IPermisValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PermisSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PermisEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		permis = PermisEntity(
			id=None,
			dossier_permis_id=data_to_dict.get('dossier_permis_id', None),
			examen_id=data_to_dict.get('examen_id', None),
			type=data_to_dict.get('type', None),
			date_delivrance=data_to_dict.get('date_delivrance', None),
			date_expiration=data_to_dict.get('date_expiration', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return permis