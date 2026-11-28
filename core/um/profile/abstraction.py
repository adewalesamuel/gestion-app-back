from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.profile import UM_Profile
from .entity import ProfileEntity

class IProfileFactory(ABC):
	@abstractmethod
	def entity_to_model(self, profile: ProfileEntity) -> UM_Profile: ...
	
	@abstractmethod
	def model_to_entity(self, model: UM_Profile) -> ProfileEntity: ...

	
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
	def get_all_by_user_id(
		self, user_id: int
	) -> List[ProfileEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[ProfileEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ProfileEntity | None: ...
	
	@abstractmethod
	def get_by_user_id(
		self, id: int, user_id: int
	) -> ProfileEntity | None: ...
	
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
	def get_all_by_user_id(
		self, user_id: int
	) -> List[ProfileEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[ProfileEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ProfileEntity: ...
	
	@abstractmethod
	def find_by_user_id(
		self, id: int | None, user_id: int
	) -> ProfileEntity: ...

	@abstractmethod
	def save(self, validated: ProfileEntity) -> ProfileEntity: ...
	
	@abstractmethod
	def save_by_user_id(
		self, validated: ProfileEntity, user_id: int
	) -> ProfileEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ProfileEntity
	) -> ProfileEntity: ...
	 
	@abstractmethod
	def update_by_user_id(
		self, id: int, validated: ProfileEntity, user_id: int
	) -> ProfileEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ProfileEntity: ...
	
	@abstractmethod
	def delete_by_user_id(
		self, id: int, user_id: int
	) -> ProfileEntity: ...