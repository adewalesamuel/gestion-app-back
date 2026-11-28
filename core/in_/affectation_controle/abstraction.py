from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.affectation_controle import AffectationControle
from .entity import AffectationControleEntity

class IAffectationControleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, affectation_controle: AffectationControleEntity) -> AffectationControle: ...
	
	@abstractmethod
	def model_to_entity(self, model: AffectationControle) -> AffectationControleEntity: ...

	
class IAffectationControleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AffectationControleEntity: ...


class IAffectationControleSerializer(ABC):
	@abstractmethod
	def serialize(self, affectation_controle: AffectationControleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, affectation_controles: List[AffectationControleEntity]
	) -> Any: ...

	
class IAffectationControleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AffectationControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationControleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AffectationControleEntity | None: ...
	
	@abstractmethod
	def save(self, affectation_controle: AffectationControleEntity) -> AffectationControleEntity: ...

	@abstractmethod
	def update(self, id: int, affectation_controle: AffectationControleEntity) -> AffectationControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationControleEntity: ...


class IAffectationControleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AffectationControleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationControleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AffectationControleEntity: ...

	@abstractmethod
	def save(self, validated: AffectationControleEntity) -> AffectationControleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AffectationControleEntity
	) -> AffectationControleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationControleEntity: ...