from typing import Any

from ....schemas.um.permission import PermissionSchema
from .abstraction import IPermissionValidator
from .entity import PermissionEntity

class PermissionValidator(IPermissionValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PermissionSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PermissionEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		permission = PermissionEntity(
			id=None,
			name=data_to_dict.get('name', None),
			description=data_to_dict.get('description', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return permission