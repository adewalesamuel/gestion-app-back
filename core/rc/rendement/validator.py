from typing import Any

from ....schemas.rc.rendement import RendementSchema
from .abstraction import IRendementValidator
from .entity import RendementEntity

class RendementValidator(IRendementValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = RendementSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> RendementEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		rendement = RendementEntity(
			id=None,
			annee=data_to_dict.get('annee', None),
			tonnageManutentionne=data_to_dict.get('tonnageManutentionne', None),
			nombreNaviresConsignes=data_to_dict.get('nombreNaviresConsignes', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return rendement