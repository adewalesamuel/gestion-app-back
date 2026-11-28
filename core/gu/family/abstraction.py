from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.family import Family
from .entity import FamilyEntity

class IFamilyFactory(ABC):
	@abstractmethod
	def entity_to_model(self, family: FamilyEntity) -> Family: ...
	
	@abstractmethod
	def model_to_entity(self, model: Family) -> FamilyEntity: ...

	
class IFamilyValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> FamilyEntity: ...


class IFamilySerializer(ABC):
	@abstractmethod
	def serialize(self, family: FamilyEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, familys: List[FamilyEntity]
	) -> Any: ...

	
class IFamilyRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[FamilyEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FamilyEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> FamilyEntity | None: ...
	
	@abstractmethod
	def save(self, family: FamilyEntity) -> FamilyEntity: ...

	@abstractmethod
	def update(self, id: int, family: FamilyEntity) -> FamilyEntity: ...

	@abstractmethod
	def delete(self, id: int) -> FamilyEntity: ...


class IFamilyService(ABC):
	@abstractmethod
	def get_all(self,) -> List[FamilyEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FamilyEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> FamilyEntity: ...

	@abstractmethod
	def save(self, validated: FamilyEntity) -> FamilyEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: FamilyEntity
	) -> FamilyEntity: ...

	@abstractmethod
	def delete(self, id: int) -> FamilyEntity: ...