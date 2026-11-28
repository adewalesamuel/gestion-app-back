from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.personne_morale import PersonneMorale
from .entity import PersonneMoraleEntity

class IPersonneMoraleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, personne_morale: PersonneMoraleEntity) -> PersonneMorale: ...
	
	@abstractmethod
	def model_to_entity(self, model: PersonneMorale) -> PersonneMoraleEntity: ...

	
class IPersonneMoraleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PersonneMoraleEntity: ...


class IPersonneMoraleSerializer(ABC):
	@abstractmethod
	def serialize(self, personne_morale: PersonneMoraleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, personne_morales: List[PersonneMoraleEntity]
	) -> Any: ...

	
class IPersonneMoraleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PersonneMoraleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneMoraleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PersonneMoraleEntity | None: ...
	
	@abstractmethod
	def save(self, personne_morale: PersonneMoraleEntity) -> PersonneMoraleEntity: ...

	@abstractmethod
	def update(self, id: int, personne_morale: PersonneMoraleEntity) -> PersonneMoraleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonneMoraleEntity: ...


class IPersonneMoraleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PersonneMoraleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneMoraleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PersonneMoraleEntity: ...

	@abstractmethod
	def save(self, validated: PersonneMoraleEntity) -> PersonneMoraleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PersonneMoraleEntity
	) -> PersonneMoraleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonneMoraleEntity: ...