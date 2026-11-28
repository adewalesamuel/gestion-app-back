from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.equipement_protection import EquipementProtection
from .entity import EquipementProtectionEntity

class IEquipementProtectionFactory(ABC):
	@abstractmethod
	def entity_to_model(self, equipement_protection: EquipementProtectionEntity) -> EquipementProtection: ...
	
	@abstractmethod
	def model_to_entity(self, model: EquipementProtection) -> EquipementProtectionEntity: ...

	
class IEquipementProtectionValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> EquipementProtectionEntity: ...


class IEquipementProtectionSerializer(ABC):
	@abstractmethod
	def serialize(self, equipement_protection: EquipementProtectionEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, equipement_protections: List[EquipementProtectionEntity]
	) -> Any: ...

	
class IEquipementProtectionRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[EquipementProtectionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementProtectionEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> EquipementProtectionEntity | None: ...
	
	@abstractmethod
	def save(self, equipement_protection: EquipementProtectionEntity) -> EquipementProtectionEntity: ...

	@abstractmethod
	def update(self, id: int, equipement_protection: EquipementProtectionEntity) -> EquipementProtectionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EquipementProtectionEntity: ...


class IEquipementProtectionService(ABC):
	@abstractmethod
	def get_all(self,) -> List[EquipementProtectionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementProtectionEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> EquipementProtectionEntity: ...

	@abstractmethod
	def save(self, validated: EquipementProtectionEntity) -> EquipementProtectionEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: EquipementProtectionEntity
	) -> EquipementProtectionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EquipementProtectionEntity: ...