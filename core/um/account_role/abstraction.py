from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.account_role import AccountRole
from .entity import AccountRoleEntity

class IAccountRoleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, account_role: AccountRoleEntity) -> AccountRole: ...
	
	@abstractmethod
	def model_to_entity(self, model: AccountRole) -> AccountRoleEntity: ...

	
class IAccountRoleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AccountRoleEntity: ...


class IAccountRoleSerializer(ABC):
	@abstractmethod
	def serialize(self, account_role: AccountRoleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, account_roles: List[AccountRoleEntity]
	) -> Any: ...

	
class IAccountRoleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AccountRoleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[AccountRoleEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AccountRoleEntity | None: ...
	
	@abstractmethod
	def get_by_user_id(
		self, id: int, user_id: int
	) -> AccountRoleEntity | None: ...
	
	@abstractmethod
	def save(self, account_role: AccountRoleEntity) -> AccountRoleEntity: ...

	@abstractmethod
	def update(self, id: int, account_role: AccountRoleEntity) -> AccountRoleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AccountRoleEntity: ...


class IAccountRoleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AccountRoleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]: ...
		
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[AccountRoleEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AccountRoleEntity: ...
	
	@abstractmethod
	def find_by_user_id(
		self, id: int | None, user_id: int
	) -> AccountRoleEntity: ...

	@abstractmethod
	def save(self, validated: AccountRoleEntity) -> AccountRoleEntity: ...
	
	@abstractmethod
	def save_by_user_id(
		self, validated: AccountRoleEntity, user_id: int
	) -> AccountRoleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AccountRoleEntity
	) -> AccountRoleEntity: ...
	 
	@abstractmethod
	def update_by_user_id(
		self, id: int, validated: AccountRoleEntity, user_id: int
	) -> AccountRoleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AccountRoleEntity: ...
	
	@abstractmethod
	def delete_by_user_id(
		self, id: int, user_id: int
	) -> AccountRoleEntity: ...