from typing import Any

from ....schemas.in_.controle import ControleSchema
from .abstraction import IControleValidator
from .entity import ControleEntity

class ControleValidator(IControleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ControleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ControleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		controle = ControleEntity(
			id=None,
			navire_id=data_to_dict.get('navire_id', None),
			date_controle=data_to_dict.get('date_controle', None),
			statut=data_to_dict.get('statut', None),
			motif=data_to_dict.get('motif', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return controle