from typing import Any

from ....schemas.in_.affectation_examen import AffectationExamenSchema
from .abstraction import IAffectationExamenValidator
from .entity import AffectationExamenEntity

class AffectationExamenValidator(IAffectationExamenValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AffectationExamenSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AffectationExamenEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		affectation_examen = AffectationExamenEntity(
			id=None,
			examen_id=data_to_dict.get('examen_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			role=data_to_dict.get('role', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return affectation_examen