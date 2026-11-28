from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.rapport_controle import RapportControle
from .entity import RapportControleEntity

class IRapportControleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, rapport_controle: RapportControleEntity) -> RapportControle: ...
	
	@abstractmethod
	def model_to_entity(self, model: RapportControle) -> RapportControleEntity: ...

	
class IRapportControleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> RapportControleEntity: ...


class IRapportControleSerializer(ABC):
	@abstractmethod
	def serialize(self, rapport_controle: RapportControleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, rapport_controles: List[RapportControleEntity]
	) -> Any: ...

	
class IRapportControleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[RapportControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportControleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> RapportControleEntity | None: ...
	
	@abstractmethod
	def save(self, rapport_controle: RapportControleEntity) -> RapportControleEntity: ...

	@abstractmethod
	def update(self, id: int, rapport_controle: RapportControleEntity) -> RapportControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportControleEntity: ...


class IRapportControleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[RapportControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportControleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> RapportControleEntity: ...

	@abstractmethod
	def save(self, validated: RapportControleEntity) -> RapportControleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: RapportControleEntity
	) -> RapportControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportControleEntity: ...