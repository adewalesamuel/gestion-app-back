from typing import Any

from ....schemas.in_.inscription_examen import InscriptionExamenSchema
from .abstraction import IInscriptionExamenValidator
from .entity import InscriptionExamenEntity

class InscriptionExamenValidator(IInscriptionExamenValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = InscriptionExamenSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> InscriptionExamenEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		inscription_examen = InscriptionExamenEntity(
			id=None,
			examen_id=data_to_dict.get('examen_id', None),
			dossier_permis_id=data_to_dict.get('dossier_permis_id', None),
			resultat=data_to_dict.get('resultat', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return inscription_examen