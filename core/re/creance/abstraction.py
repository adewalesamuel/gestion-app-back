from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.creance import Creance
from .entity import CreanceEntity

class ICreanceFactory(ABC):
	@abstractmethod
	def entity_to_model(self, creance: CreanceEntity) -> Creance: ...
	
	@abstractmethod
	def model_to_entity(self, model: Creance) -> CreanceEntity: ...

	
class ICreanceValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CreanceEntity: ...


class ICreanceSerializer(ABC):
	@abstractmethod
	def serialize(self, creance: CreanceEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, creances: List[CreanceEntity]
	) -> Any: ...

	
class ICreanceRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CreanceEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CreanceEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CreanceEntity | None: ...
	
	@abstractmethod
	def save(self, creance: CreanceEntity) -> CreanceEntity: ...

	@abstractmethod
	def update(self, id: int, creance: CreanceEntity) -> CreanceEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CreanceEntity: ...


class ICreanceService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CreanceEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CreanceEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CreanceEntity: ...

	@abstractmethod
	def save(self, validated: CreanceEntity) -> CreanceEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CreanceEntity
	) -> CreanceEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CreanceEntity: ...