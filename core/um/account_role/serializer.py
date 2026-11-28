from typing import Any, List

from ....schemas.um.account_role import AccountRoleSchema
from .abstraction import IAccountRoleFactory, IAccountRoleSerializer
from .entity import AccountRoleEntity

class AccountRoleSerializer(IAccountRoleSerializer):
	def __init__(self, factory: IAccountRoleFactory):
		self.schema = AccountRoleSchema
		self.factory = factory

	def serialize(self, account_role: AccountRoleEntity):
		model = self.factory.entity_to_model(account_role)
		return self.schema().dump(model)

	def serialize_many(
		self, account_roles: List[AccountRoleEntity]
	) -> Any:
		model_list = map(
			lambda account_role: self.factory.entity_to_model(account_role),
			account_roles
		)
		return self.schema(many=True).dump(list(model_list))