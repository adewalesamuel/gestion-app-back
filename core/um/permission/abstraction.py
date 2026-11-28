from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.permission import Permission
from .entity import PermissionEntity

class IPermissionFactory(ABC):
	@abstractmethod
	def entity_to_model(self, permission: PermissionEntity) -> Permission: ...
	
	@abstractmethod
	def model_to_entity(self, model: Permission) -> PermissionEntity: ...

	
class IPermissionValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PermissionEntity: ...


class IPermissionSerializer(ABC):
	@abstractmethod
	def serialize(self, permission: PermissionEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, permissions: List[PermissionEntity]
	) -> Any: ...

	
class IPermissionRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PermissionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermissionEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PermissionEntity | None: ...
	
	@abstractmethod
	def save(self, permission: PermissionEntity) -> PermissionEntity: ...

	@abstractmethod
	def update(self, id: int, permission: PermissionEntity) -> PermissionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PermissionEntity: ...


class IPermissionService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PermissionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermissionEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PermissionEntity: ...

	@abstractmethod
	def save(self, validated: PermissionEntity) -> PermissionEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PermissionEntity
	) -> PermissionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PermissionEntity: ...