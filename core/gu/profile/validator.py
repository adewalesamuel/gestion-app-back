from typing import Any

from ...schemas.profile import ProfileSchema
from .abstraction import IProfileValidator
from .entity import ProfileEntity

class ProfileValidator(IProfileValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ProfileSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ProfileEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		profile = ProfileEntity(
			id=None,
			profile_id=data_to_dict.get('profile_id', None),
			role=data_to_dict.get('role', None),
			description=data_to_dict.get('description', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return profile