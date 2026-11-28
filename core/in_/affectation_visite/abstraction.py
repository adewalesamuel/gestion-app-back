from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.affectation_visite import AffectationVisite
from .entity import AffectationVisiteEntity

class IAffectationVisiteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, affectation_visite: AffectationVisiteEntity) -> AffectationVisite: ...
	
	@abstractmethod
	def model_to_entity(self, model: AffectationVisite) -> AffectationVisiteEntity: ...

	
class IAffectationVisiteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AffectationVisiteEntity: ...


class IAffectationVisiteSerializer(ABC):
	@abstractmethod
	def serialize(self, affectation_visite: AffectationVisiteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, affectation_visites: List[AffectationVisiteEntity]
	) -> Any: ...

	
class IAffectationVisiteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AffectationVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationVisiteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AffectationVisiteEntity | None: ...
	
	@abstractmethod
	def save(self, affectation_visite: AffectationVisiteEntity) -> AffectationVisiteEntity: ...

	@abstractmethod
	def update(self, id: int, affectation_visite: AffectationVisiteEntity) -> AffectationVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationVisiteEntity: ...


class IAffectationVisiteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AffectationVisiteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationVisiteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AffectationVisiteEntity: ...

	@abstractmethod
	def save(self, validated: AffectationVisiteEntity) -> AffectationVisiteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AffectationVisiteEntity
	) -> AffectationVisiteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AffectationVisiteEntity: ...