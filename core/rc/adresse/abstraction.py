from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.adresse import Adresse
from .entity import AdresseEntity

class IAdresseFactory(ABC):
	@abstractmethod
	def entity_to_model(self, adresse: AdresseEntity) -> Adresse: ...
	
	@abstractmethod
	def model_to_entity(self, model: Adresse) -> AdresseEntity: ...

	
class IAdresseValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> AdresseEntity: ...


class IAdresseSerializer(ABC):
	@abstractmethod
	def serialize(self, adresse: AdresseEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, adresses: List[AdresseEntity]
	) -> Any: ...

	
class IAdresseRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[AdresseEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdresseEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> AdresseEntity | None: ...
	
	@abstractmethod
	def save(self, adresse: AdresseEntity) -> AdresseEntity: ...

	@abstractmethod
	def update(self, id: int, adresse: AdresseEntity) -> AdresseEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AdresseEntity: ...


class IAdresseService(ABC):
	@abstractmethod
	def get_all(self,) -> List[AdresseEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdresseEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> AdresseEntity: ...

	@abstractmethod
	def save(self, validated: AdresseEntity) -> AdresseEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: AdresseEntity
	) -> AdresseEntity: ...

	@abstractmethod
	def delete(self, id: int) -> AdresseEntity: ...