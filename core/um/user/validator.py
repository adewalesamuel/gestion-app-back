from typing import Any

from ....schemas.um.user import UserSchema
from .abstraction import IUserValidator
from .entity import UserEntity

class UserValidator(IUserValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = UserSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> UserEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		user = UserEntity(
			id=None,
			username=data_to_dict.get('username', None),
			full_name=data_to_dict.get('full_name', None),
			email=data_to_dict.get('email', None),
			passowrd=data_to_dict.get('passowrd', None),
			status=data_to_dict.get('status', None),
			metadata_=data_to_dict.get('metadata_', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return user