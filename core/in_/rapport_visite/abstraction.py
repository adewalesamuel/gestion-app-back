from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.rapport_visite import RapportVisite
from .entity import RapportVisiteEntity

class IRapportVisiteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, rapport_visite: RapportVisiteEntity) -> RapportVisite: ...
	
	@abstractmethod
	def model_to_entity(self, model: RapportVisite) -> RapportVisiteEntity: ...

	
class IRapportVisiteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> RapportVisiteEntity: ...


class IRapportVisiteSerializer(ABC):
	@abstractmethod
	def serialize(self, rapport_visite: RapportVisiteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, rapport_visites: List[RapportVisiteEntity]
	) -> Any: ...

	
class IRapportVisiteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[RapportVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportVisiteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> RapportVisiteEntity | None: ...
	
	@abstractmethod
	def save(self, rapport_visite: RapportVisiteEntity) -> RapportVisiteEntity: ...

	@abstractmethod
	def update(self, id: int, rapport_visite: RapportVisiteEntity) -> RapportVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportVisiteEntity: ...


class IRapportVisiteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[RapportVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportVisiteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> RapportVisiteEntity: ...

	@abstractmethod
	def save(self, validated: RapportVisiteEntity) -> RapportVisiteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: RapportVisiteEntity
	) -> RapportVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> RapportVisiteEntity: ...