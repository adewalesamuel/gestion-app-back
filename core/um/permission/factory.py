import dateutil
from datetime import datetime

from ....models.um.permission import Permission
from .abstraction import IPermissionFactory
from .entity import PermissionEntity

class PermissionFactory(IPermissionFactory):
	def __int__(self):
		pass

	def entity_to_model(self, permission: PermissionEntity) -> Permission:
		return Permission(
			id=permission.id,
			name=permission.name,
			description=permission.description,
			created_at=self.parse_str_to_date(permission.created_at),
			updated_at=self.parse_str_to_date(permission.updated_at),
			deleted_at=self.parse_str_to_date(permission.deleted_at),
		)

	def model_to_entity(self, model: Permission) -> PermissionEntity:
		return PermissionEntity(
			id=model.id,
			name=model.name,
			description=model.description,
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