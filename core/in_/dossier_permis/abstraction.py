from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.dossier_permis import DossierPermis
from .entity import DossierPermisEntity

class IDossierPermisFactory(ABC):
	@abstractmethod
	def entity_to_model(self, dossier_permis: DossierPermisEntity) -> DossierPermis: ...
	
	@abstractmethod
	def model_to_entity(self, model: DossierPermis) -> DossierPermisEntity: ...

	
class IDossierPermisValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DossierPermisEntity: ...


class IDossierPermisSerializer(ABC):
	@abstractmethod
	def serialize(self, dossier_permis: DossierPermisEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, dossier_permiss: List[DossierPermisEntity]
	) -> Any: ...

	
class IDossierPermisRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DossierPermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DossierPermisEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DossierPermisEntity | None: ...
	
	@abstractmethod
	def save(self, dossier_permis: DossierPermisEntity) -> DossierPermisEntity: ...

	@abstractmethod
	def update(self, id: int, dossier_permis: DossierPermisEntity) -> DossierPermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DossierPermisEntity: ...


class IDossierPermisService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DossierPermisEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DossierPermisEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DossierPermisEntity: ...

	@abstractmethod
	def save(self, validated: DossierPermisEntity) -> DossierPermisEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DossierPermisEntity
	) -> DossierPermisEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DossierPermisEntity: ...