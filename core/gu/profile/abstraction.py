from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.profile import Profile
from .entity import ProfileEntity

class IProfileFactory(ABC):
	@abstractmethod
	def entity_to_model(self, profile: ProfileEntity) -> Profile: ...
	
	@abstractmethod
	def model_to_entity(self, model: Profile) -> ProfileEntity: ...

	
class IProfileValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ProfileEntity: ...


class IProfileSerializer(ABC):
	@abstractmethod
	def serialize(self, profile: ProfileEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, profiles: List[ProfileEntity]
	) -> Any: ...

	
class IProfileRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ProfileEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ProfileEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ProfileEntity | None: ...
	
	@abstractmethod
	def save(self, profile: ProfileEntity) -> ProfileEntity: ...

	@abstractmethod
	def update(self, id: int, profile: ProfileEntity) -> ProfileEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ProfileEntity: ...


class IProfileService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ProfileEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ProfileEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ProfileEntity: ...

	@abstractmethod
	def save(self, validated: ProfileEntity) -> ProfileEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ProfileEntity
	) -> ProfileEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ProfileEntity: ...