from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.personne_physique import PersonnePhysique
from .entity import PersonnePhysiqueEntity

class IPersonnePhysiqueFactory(ABC):
	@abstractmethod
	def entity_to_model(self, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysique: ...
	
	@abstractmethod
	def model_to_entity(self, model: PersonnePhysique) -> PersonnePhysiqueEntity: ...

	
class IPersonnePhysiqueValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PersonnePhysiqueEntity: ...


class IPersonnePhysiqueSerializer(ABC):
	@abstractmethod
	def serialize(self, personne_physique: PersonnePhysiqueEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, personne_physiques: List[PersonnePhysiqueEntity]
	) -> Any: ...

	
class IPersonnePhysiqueRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PersonnePhysiqueEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonnePhysiqueEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PersonnePhysiqueEntity | None: ...
	
	@abstractmethod
	def save(self, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysiqueEntity: ...

	@abstractmethod
	def update(self, id: int, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysiqueEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonnePhysiqueEntity: ...


class IPersonnePhysiqueService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PersonnePhysiqueEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonnePhysiqueEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PersonnePhysiqueEntity: ...

	@abstractmethod
	def save(self, validated: PersonnePhysiqueEntity) -> PersonnePhysiqueEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PersonnePhysiqueEntity
	) -> PersonnePhysiqueEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonnePhysiqueEntity: ...