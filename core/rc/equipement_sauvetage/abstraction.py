from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.equipement_sauvetage import EquipementSauvetage
from .entity import EquipementSauvetageEntity

class IEquipementSauvetageFactory(ABC):
	@abstractmethod
	def entity_to_model(self, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetage: ...
	
	@abstractmethod
	def model_to_entity(self, model: EquipementSauvetage) -> EquipementSauvetageEntity: ...

	
class IEquipementSauvetageValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> EquipementSauvetageEntity: ...


class IEquipementSauvetageSerializer(ABC):
	@abstractmethod
	def serialize(self, equipement_sauvetage: EquipementSauvetageEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, equipement_sauvetages: List[EquipementSauvetageEntity]
	) -> Any: ...

	
class IEquipementSauvetageRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[EquipementSauvetageEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementSauvetageEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> EquipementSauvetageEntity | None: ...
	
	@abstractmethod
	def save(self, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetageEntity: ...

	@abstractmethod
	def update(self, id: int, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetageEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EquipementSauvetageEntity: ...


class IEquipementSauvetageService(ABC):
	@abstractmethod
	def get_all(self,) -> List[EquipementSauvetageEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementSauvetageEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> EquipementSauvetageEntity: ...

	@abstractmethod
	def save(self, validated: EquipementSauvetageEntity) -> EquipementSauvetageEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: EquipementSauvetageEntity
	) -> EquipementSauvetageEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EquipementSauvetageEntity: ...