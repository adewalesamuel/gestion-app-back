import dateutil
from datetime import datetime

from ....models.um.account_role import AccountRole
from .abstraction import IAccountRoleFactory
from .entity import AccountRoleEntity

class AccountRoleFactory(IAccountRoleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, account_role: AccountRoleEntity) -> AccountRole:
		return AccountRole(
			id=account_role.id,
			user_id=account_role.user_id,
			role=account_role.role,
			created_at=self.parse_str_to_date(account_role.created_at),
			updated_at=self.parse_str_to_date(account_role.updated_at),
			deleted_at=self.parse_str_to_date(account_role.deleted_at),
		)

	def model_to_entity(self, model: AccountRole) -> AccountRoleEntity:
		return AccountRoleEntity(
			id=model.id,
			user_id=model.user_id,
			role=model.role,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None