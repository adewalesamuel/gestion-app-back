from typing import Any

from ....schemas.in_.rapport_controle import RapportControleSchema
from .abstraction import IRapportControleValidator
from .entity import RapportControleEntity

class RapportControleValidator(IRapportControleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = RapportControleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> RapportControleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		rapport_controle = RapportControleEntity(
			id=None,
			controle_id=data_to_dict.get('controle_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			date_rapport=data_to_dict.get('date_rapport', None),
			observations=data_to_dict.get('observations', None),
			url_document=data_to_dict.get('url_document', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return rapport_controle