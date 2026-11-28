from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.effectif import Effectif
from .entity import EffectifEntity

class IEffectifFactory(ABC):
	@abstractmethod
	def entity_to_model(self, effectif: EffectifEntity) -> Effectif: ...
	
	@abstractmethod
	def model_to_entity(self, model: Effectif) -> EffectifEntity: ...

	
class IEffectifValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> EffectifEntity: ...


class IEffectifSerializer(ABC):
	@abstractmethod
	def serialize(self, effectif: EffectifEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, effectifs: List[EffectifEntity]
	) -> Any: ...

	
class IEffectifRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[EffectifEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EffectifEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> EffectifEntity | None: ...
	
	@abstractmethod
	def save(self, effectif: EffectifEntity) -> EffectifEntity: ...

	@abstractmethod
	def update(self, id: int, effectif: EffectifEntity) -> EffectifEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EffectifEntity: ...


class IEffectifService(ABC):
	@abstractmethod
	def get_all(self,) -> List[EffectifEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EffectifEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> EffectifEntity: ...

	@abstractmethod
	def save(self, validated: EffectifEntity) -> EffectifEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: EffectifEntity
	) -> EffectifEntity: ...

	@abstractmethod
	def delete(self, id: int) -> EffectifEntity: ...