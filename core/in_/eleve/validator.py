from typing import Any

from ....schemas.in_.eleve import EleveSchema
from .abstraction import IEleveValidator
from .entity import EleveEntity

class EleveValidator(IEleveValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = EleveSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> EleveEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		eleve = EleveEntity(
			id=None,
			client_id=data_to_dict.get('client_id', None),
			nom=data_to_dict.get('nom', None),
			date_naissance=data_to_dict.get('date_naissance', None),
			genre=data_to_dict.get('genre', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return eleve