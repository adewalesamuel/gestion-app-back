from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.inscription_examen import InscriptionExamen
from .entity import InscriptionExamenEntity

class IInscriptionExamenFactory(ABC):
	@abstractmethod
	def entity_to_model(self, inscription_examen: InscriptionExamenEntity) -> InscriptionExamen: ...
	
	@abstractmethod
	def model_to_entity(self, model: InscriptionExamen) -> InscriptionExamenEntity: ...

	
class IInscriptionExamenValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> InscriptionExamenEntity: ...


class IInscriptionExamenSerializer(ABC):
	@abstractmethod
	def serialize(self, inscription_examen: InscriptionExamenEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, inscription_examens: List[InscriptionExamenEntity]
	) -> Any: ...

	
class IInscriptionExamenRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[InscriptionExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InscriptionExamenEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> InscriptionExamenEntity | None: ...
	
	@abstractmethod
	def save(self, inscription_examen: InscriptionExamenEntity) -> InscriptionExamenEntity: ...

	@abstractmethod
	def update(self, id: int, inscription_examen: InscriptionExamenEntity) -> InscriptionExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> InscriptionExamenEntity: ...


class IInscriptionExamenService(ABC):
	@abstractmethod
	def get_all(self,) -> List[InscriptionExamenEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InscriptionExamenEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> InscriptionExamenEntity: ...

	@abstractmethod
	def save(self, validated: InscriptionExamenEntity) -> InscriptionExamenEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: InscriptionExamenEntity
	) -> InscriptionExamenEntity: ...

	@abstractmethod
	def delete(self, id: int) -> InscriptionExamenEntity: ...