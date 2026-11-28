from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.masse_salariale import MasseSalariale
from .entity import MasseSalarialeEntity

class IMasseSalarialeFactory(ABC):
	@abstractmethod
	def entity_to_model(self, masse_salariale: MasseSalarialeEntity) -> MasseSalariale: ...
	
	@abstractmethod
	def model_to_entity(self, model: MasseSalariale) -> MasseSalarialeEntity: ...

	
class IMasseSalarialeValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> MasseSalarialeEntity: ...


class IMasseSalarialeSerializer(ABC):
	@abstractmethod
	def serialize(self, masse_salariale: MasseSalarialeEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, masse_salariales: List[MasseSalarialeEntity]
	) -> Any: ...

	
class IMasseSalarialeRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[MasseSalarialeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[MasseSalarialeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> MasseSalarialeEntity | None: ...
	
	@abstractmethod
	def save(self, masse_salariale: MasseSalarialeEntity) -> MasseSalarialeEntity: ...

	@abstractmethod
	def update(self, id: int, masse_salariale: MasseSalarialeEntity) -> MasseSalarialeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> MasseSalarialeEntity: ...


class IMasseSalarialeService(ABC):
	@abstractmethod
	def get_all(self,) -> List[MasseSalarialeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[MasseSalarialeEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> MasseSalarialeEntity: ...

	@abstractmethod
	def save(self, validated: MasseSalarialeEntity) -> MasseSalarialeEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: MasseSalarialeEntity
	) -> MasseSalarialeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> MasseSalarialeEntity: ...