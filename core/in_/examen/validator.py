from typing import Any

from ....schemas.in_.examen import ExamenSchema
from .abstraction import IExamenValidator
from .entity import ExamenEntity

class ExamenValidator(IExamenValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ExamenSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ExamenEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		examen = ExamenEntity(
			id=None,
			demande_permis_id=data_to_dict.get('demande_permis_id', None),
			type=data_to_dict.get('type', None),
			date_examen=data_to_dict.get('date_examen', None),
			lieu=data_to_dict.get('lieu', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return examen