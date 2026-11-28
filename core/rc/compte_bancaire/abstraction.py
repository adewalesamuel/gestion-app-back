from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.compte_bancaire import CompteBancaire
from .entity import CompteBancaireEntity

class ICompteBancaireFactory(ABC):
	@abstractmethod
	def entity_to_model(self, compte_bancaire: CompteBancaireEntity) -> CompteBancaire: ...
	
	@abstractmethod
	def model_to_entity(self, model: CompteBancaire) -> CompteBancaireEntity: ...

	
class ICompteBancaireValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CompteBancaireEntity: ...


class ICompteBancaireSerializer(ABC):
	@abstractmethod
	def serialize(self, compte_bancaire: CompteBancaireEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, compte_bancaires: List[CompteBancaireEntity]
	) -> Any: ...

	
class ICompteBancaireRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CompteBancaireEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompteBancaireEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CompteBancaireEntity | None: ...
	
	@abstractmethod
	def save(self, compte_bancaire: CompteBancaireEntity) -> CompteBancaireEntity: ...

	@abstractmethod
	def update(self, id: int, compte_bancaire: CompteBancaireEntity) -> CompteBancaireEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CompteBancaireEntity: ...


class ICompteBancaireService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CompteBancaireEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompteBancaireEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CompteBancaireEntity: ...

	@abstractmethod
	def save(self, validated: CompteBancaireEntity) -> CompteBancaireEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CompteBancaireEntity
	) -> CompteBancaireEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CompteBancaireEntity: ...