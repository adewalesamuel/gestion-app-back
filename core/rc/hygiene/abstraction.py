from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.hygiene import Hygiene
from .entity import HygieneEntity

class IHygieneFactory(ABC):
	@abstractmethod
	def entity_to_model(self, hygiene: HygieneEntity) -> Hygiene: ...
	
	@abstractmethod
	def model_to_entity(self, model: Hygiene) -> HygieneEntity: ...

	
class IHygieneValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> HygieneEntity: ...


class IHygieneSerializer(ABC):
	@abstractmethod
	def serialize(self, hygiene: HygieneEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, hygienes: List[HygieneEntity]
	) -> Any: ...

	
class IHygieneRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[HygieneEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[HygieneEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> HygieneEntity | None: ...
	
	@abstractmethod
	def save(self, hygiene: HygieneEntity) -> HygieneEntity: ...

	@abstractmethod
	def update(self, id: int, hygiene: HygieneEntity) -> HygieneEntity: ...

	@abstractmethod
	def delete(self, id: int) -> HygieneEntity: ...


class IHygieneService(ABC):
	@abstractmethod
	def get_all(self,) -> List[HygieneEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[HygieneEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> HygieneEntity: ...

	@abstractmethod
	def save(self, validated: HygieneEntity) -> HygieneEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: HygieneEntity
	) -> HygieneEntity: ...

	@abstractmethod
	def delete(self, id: int) -> HygieneEntity: ...