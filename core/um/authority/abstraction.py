from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.authority import Authority
from .entity import AuthorityEntity

class IAuthorityFactory(ABC):
	@abstractmethod
	def entity_to_model(self, authority: AuthorityEntity) -> Authority: ...
	
	@abstractmethod
	def model_to_entity(self, model: Authority) -> AuthorityEntity: ...

	
class IAuthorityValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AuthorityEntity: ...


class IAuthoritySerializer(ABC):
	@abstractmethod
	def serialize(self, authority: AuthorityEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, authoritys: List[AuthorityEntity]
	) -> Any: ...

	
class IAuthorityRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AuthorityEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[AuthorityEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AuthorityEntity | None: ...
	
	@abstractmethod
	def get_by_user_id(
		self, id: int, user_id: int
	) -> AuthorityEntity | None: ...
	
	@abstractmethod
	def save(self, authority: AuthorityEntity) -> AuthorityEntity: ...

	@abstractmethod
	def update(self, id: int, authority: AuthorityEntity) -> AuthorityEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AuthorityEntity: ...


class IAuthorityService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AuthorityEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]: ...
		
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[AuthorityEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AuthorityEntity: ...
	
	@abstractmethod
	def find_by_user_id(
		self, id: int | None, user_id: int
	) -> AuthorityEntity: ...

	@abstractmethod
	def save(self, validated: AuthorityEntity) -> AuthorityEntity: ...
	
	@abstractmethod
	def save_by_user_id(
		self, validated: AuthorityEntity, user_id: int
	) -> AuthorityEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AuthorityEntity
	) -> AuthorityEntity: ...
	 
	@abstractmethod
	def update_by_user_id(
		self, id: int, validated: AuthorityEntity, user_id: int
	) -> AuthorityEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AuthorityEntity: ...
	
	@abstractmethod
	def delete_by_user_id(
		self, id: int, user_id: int
	) -> AuthorityEntity: ...