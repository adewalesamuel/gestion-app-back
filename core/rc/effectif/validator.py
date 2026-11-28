from typing import Any

from ....schemas.rc.effectif import EffectifSchema
from .abstraction import IEffectifValidator
from .entity import EffectifEntity

class EffectifValidator(IEffectifValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = EffectifSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> EffectifEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		effectif = EffectifEntity(
			id=None,
			annee=data_to_dict.get('annee', None),
			parCategorie=data_to_dict.get('parCategorie', None),
			total=data_to_dict.get('total', None),
			nationalites=data_to_dict.get('nationalites', None),
			previsionnel=data_to_dict.get('previsionnel', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return effectif