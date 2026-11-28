from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.navigation_info import NavigationInfo
from .entity import NavigationInfoEntity

class INavigationInfoFactory(ABC):
	@abstractmethod
	def entity_to_model(self, navigation_info: NavigationInfoEntity) -> NavigationInfo: ...
	
	@abstractmethod
	def model_to_entity(self, model: NavigationInfo) -> NavigationInfoEntity: ...

	
class INavigationInfoValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> NavigationInfoEntity: ...


class INavigationInfoSerializer(ABC):
	@abstractmethod
	def serialize(self, navigation_info: NavigationInfoEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, navigation_infos: List[NavigationInfoEntity]
	) -> Any: ...

	
class INavigationInfoRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[NavigationInfoEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavigationInfoEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> NavigationInfoEntity | None: ...
	
	@abstractmethod
	def save(self, navigation_info: NavigationInfoEntity) -> NavigationInfoEntity: ...

	@abstractmethod
	def update(self, id: int, navigation_info: NavigationInfoEntity) -> NavigationInfoEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NavigationInfoEntity: ...


class INavigationInfoService(ABC):
	@abstractmethod
	def get_all(self,) -> List[NavigationInfoEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavigationInfoEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> NavigationInfoEntity: ...

	@abstractmethod
	def save(self, validated: NavigationInfoEntity) -> NavigationInfoEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: NavigationInfoEntity
	) -> NavigationInfoEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NavigationInfoEntity: ...