from typing import Any, List

from ....schemas.um.permission import PermissionSchema
from .abstraction import IPermissionFactory, IPermissionSerializer
from .entity import PermissionEntity

class PermissionSerializer(IPermissionSerializer):
	def __init__(self, factory: IPermissionFactory):
		self.schema = PermissionSchema
		self.factory = factory

	def serialize(self, permission: PermissionEntity):
		model = self.factory.entity_to_model(permission)
		return self.schema().dump(model)

	def serialize_many(
		self, permissions: List[PermissionEntity]
	) -> Any:
		model_list = map(
			lambda permission: self.factory.entity_to_model(permission),
			permissions
		)
		return self.schema(many=True).dump(list(model_list))