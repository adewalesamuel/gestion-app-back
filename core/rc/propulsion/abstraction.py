from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.propulsion import Propulsion
from .entity import PropulsionEntity

class IPropulsionFactory(ABC):
	@abstractmethod
	def entity_to_model(self, propulsion: PropulsionEntity) -> Propulsion: ...
	
	@abstractmethod
	def model_to_entity(self, model: Propulsion) -> PropulsionEntity: ...

	
class IPropulsionValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PropulsionEntity: ...


class IPropulsionSerializer(ABC):
	@abstractmethod
	def serialize(self, propulsion: PropulsionEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, propulsions: List[PropulsionEntity]
	) -> Any: ...

	
class IPropulsionRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PropulsionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PropulsionEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PropulsionEntity | None: ...
	
	@abstractmethod
	def save(self, propulsion: PropulsionEntity) -> PropulsionEntity: ...

	@abstractmethod
	def update(self, id: int, propulsion: PropulsionEntity) -> PropulsionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PropulsionEntity: ...


class IPropulsionService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PropulsionEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PropulsionEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PropulsionEntity: ...

	@abstractmethod
	def save(self, validated: PropulsionEntity) -> PropulsionEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PropulsionEntity
	) -> PropulsionEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PropulsionEntity: ...