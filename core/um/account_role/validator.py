from typing import Any

from ....schemas.um.account_role import AccountRoleSchema
from .abstraction import IAccountRoleValidator
from .entity import AccountRoleEntity

class AccountRoleValidator(IAccountRoleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AccountRoleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AccountRoleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		account_role = AccountRoleEntity(
			id=None,
			user_id=data_to_dict.get('user_id', None),
			role=data_to_dict.get('role', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return account_role