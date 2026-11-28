from typing import Any

from ...schemas.demarche import DemarcheSchema
from .abstraction import IDemarcheValidator
from .entity import DemarcheEntity

class DemarcheValidator(IDemarcheValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DemarcheSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DemarcheEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		demarche = DemarcheEntity(
			id=None,
			family_id=data_to_dict.get('family_id', None),
			parentDemarche_id=data_to_dict.get('parentDemarche_id', None),
			code=data_to_dict.get('code', None),
			title=data_to_dict.get('title', None),
			price=data_to_dict.get('price', None),
			description=data_to_dict.get('description', None),
			fileform=data_to_dict.get('fileform', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return demarche