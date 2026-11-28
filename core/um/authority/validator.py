from typing import Any

from ....schemas.um.authority import AuthoritySchema
from .abstraction import IAuthorityValidator
from .entity import AuthorityEntity

class AuthorityValidator(IAuthorityValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AuthoritySchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AuthorityEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		authority = AuthorityEntity(
			id=None,
			user_id=data_to_dict.get('user_id', None),
			name=data_to_dict.get('name', None),
			description=data_to_dict.get('description', None),
			permissions=data_to_dict.get('permissions', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return authority