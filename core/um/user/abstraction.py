from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.user import User
from .entity import UserEntity

class IUserFactory(ABC):
	@abstractmethod
	def entity_to_model(self, user: UserEntity) -> User: ...
	
	@abstractmethod
	def model_to_entity(self, model: User) -> UserEntity: ...

	
class IUserValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> UserEntity: ...


class IUserSerializer(ABC):
	@abstractmethod
	def serialize(self, user: UserEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, users: List[UserEntity]
	) -> Any: ...

	
class IUserRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[UserEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UserEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> UserEntity | None: ...
	
	@abstractmethod
	def get_by_email(self, email: str) -> UserEntity | None: ...
	
	@abstractmethod
	def save(self, user: UserEntity) -> UserEntity: ...

	@abstractmethod
	def update(self, id: int, user: UserEntity) -> UserEntity: ...

	@abstractmethod
	def delete(self, id: int) -> UserEntity: ...


class IUserService(ABC):
	@abstractmethod
	def get_all(self,) -> List[UserEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UserEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> UserEntity: ...

	@abstractmethod
	def save(self, validated: UserEntity) -> UserEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: UserEntity
	) -> UserEntity: ...

	@abstractmethod
	def delete(self, id: int) -> UserEntity: ...