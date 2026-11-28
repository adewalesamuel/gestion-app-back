from typing import Any

from ....schemas.in_.rapport_examen import RapportExamenSchema
from .abstraction import IRapportExamenValidator
from .entity import RapportExamenEntity

class RapportExamenValidator(IRapportExamenValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = RapportExamenSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> RapportExamenEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		rapport_examen = RapportExamenEntity(
			id=None,
			examen_id=data_to_dict.get('examen_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			date_rapport=data_to_dict.get('date_rapport', None),
			url_document=data_to_dict.get('url_document', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return rapport_examen