from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.controle import Controle
from .entity import ControleEntity

class IControleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, controle: ControleEntity) -> Controle: ...
	
	@abstractmethod
	def model_to_entity(self, model: Controle) -> ControleEntity: ...

	
class IControleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ControleEntity: ...


class IControleSerializer(ABC):
	@abstractmethod
	def serialize(self, controle: ControleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, controles: List[ControleEntity]
	) -> Any: ...

	
class IControleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ControleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ControleEntity | None: ...
	
	@abstractmethod
	def save(self, controle: ControleEntity) -> ControleEntity: ...

	@abstractmethod
	def update(self, id: int, controle: ControleEntity) -> ControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ControleEntity: ...


class IControleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ControleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ControleEntity: ...

	@abstractmethod
	def save(self, validated: ControleEntity) -> ControleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ControleEntity
	) -> ControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ControleEntity: ...