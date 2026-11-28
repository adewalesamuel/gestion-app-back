from typing import Any

from ....schemas.gu.family import FamilySchema
from .abstraction import IFamilyValidator
from .entity import FamilyEntity

class FamilyValidator(IFamilyValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = FamilySchema

	def validate(
		self, data: Any, partial: bool = False
	) -> FamilyEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		family = FamilyEntity(
			id=None,
			family_id=data_to_dict.get('family_id', None),
			title=data_to_dict.get('title', None),
			description=data_to_dict.get('description', None),
			price=data_to_dict.get('price', None),
			code=data_to_dict.get('code', None),
			createdby=data_to_dict.get('createdby', None),
			updatedby=data_to_dict.get('updatedby', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return family