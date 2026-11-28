from typing import Any

from ....schemas.in_.affectation_visite import AffectationVisiteSchema
from .abstraction import IAffectationVisiteValidator
from .entity import AffectationVisiteEntity

class AffectationVisiteValidator(IAffectationVisiteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AffectationVisiteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AffectationVisiteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		affectation_visite = AffectationVisiteEntity(
			id=None,
			visite_id=data_to_dict.get('visite_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			role=data_to_dict.get('role', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return affectation_visite