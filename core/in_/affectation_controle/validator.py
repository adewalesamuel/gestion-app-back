from typing import Any

from ....schemas.in_.affectation_controle import AffectationControleSchema
from .abstraction import IAffectationControleValidator
from .entity import AffectationControleEntity

class AffectationControleValidator(IAffectationControleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AffectationControleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AffectationControleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		affectation_controle = AffectationControleEntity(
			id=None,
			controle_id=data_to_dict.get('controle_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			role=data_to_dict.get('role', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return affectation_controle