from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.partenaire_commercial import PartenaireCommercial
from .entity import PartenaireCommercialEntity

class IPartenaireCommercialFactory(ABC):
	@abstractmethod
	def entity_to_model(self, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercial: ...
	
	@abstractmethod
	def model_to_entity(self, model: PartenaireCommercial) -> PartenaireCommercialEntity: ...

	
class IPartenaireCommercialValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PartenaireCommercialEntity: ...


class IPartenaireCommercialSerializer(ABC):
	@abstractmethod
	def serialize(self, partenaire_commercial: PartenaireCommercialEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, partenaire_commercials: List[PartenaireCommercialEntity]
	) -> Any: ...

	
class IPartenaireCommercialRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PartenaireCommercialEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PartenaireCommercialEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PartenaireCommercialEntity | None: ...
	
	@abstractmethod
	def save(self, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercialEntity: ...

	@abstractmethod
	def update(self, id: int, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercialEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PartenaireCommercialEntity: ...


class IPartenaireCommercialService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PartenaireCommercialEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PartenaireCommercialEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PartenaireCommercialEntity: ...

	@abstractmethod
	def save(self, validated: PartenaireCommercialEntity) -> PartenaireCommercialEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PartenaireCommercialEntity
	) -> PartenaireCommercialEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PartenaireCommercialEntity: ...