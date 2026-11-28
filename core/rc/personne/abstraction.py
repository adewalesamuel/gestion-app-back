from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.personne import Personne
from .entity import PersonneEntity

class IPersonneFactory(ABC):
	@abstractmethod
	def entity_to_model(self, personne: PersonneEntity) -> Personne: ...
	
	@abstractmethod
	def model_to_entity(self, model: Personne) -> PersonneEntity: ...

	
class IPersonneValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PersonneEntity: ...


class IPersonneSerializer(ABC):
	@abstractmethod
	def serialize(self, personne: PersonneEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, personnes: List[PersonneEntity]
	) -> Any: ...

	
class IPersonneRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PersonneEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PersonneEntity | None: ...
	
	@abstractmethod
	def save(self, personne: PersonneEntity) -> PersonneEntity: ...

	@abstractmethod
	def update(self, id: int, personne: PersonneEntity) -> PersonneEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonneEntity: ...


class IPersonneService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PersonneEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PersonneEntity: ...

	@abstractmethod
	def save(self, validated: PersonneEntity) -> PersonneEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PersonneEntity
	) -> PersonneEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PersonneEntity: ...