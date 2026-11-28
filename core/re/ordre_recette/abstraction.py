from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.ordre_recette import OrdreRecette
from .entity import OrdreRecetteEntity

class IOrdreRecetteFactory(ABC):
	@abstractmethod
	def entity_to_model(self, ordre_recette: OrdreRecetteEntity) -> OrdreRecette: ...
	
	@abstractmethod
	def model_to_entity(self, model: OrdreRecette) -> OrdreRecetteEntity: ...

	
class IOrdreRecetteValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> OrdreRecetteEntity: ...


class IOrdreRecetteSerializer(ABC):
	@abstractmethod
	def serialize(self, ordre_recette: OrdreRecetteEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, ordre_recettes: List[OrdreRecetteEntity]
	) -> Any: ...

	
class IOrdreRecetteRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[OrdreRecetteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[OrdreRecetteEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> OrdreRecetteEntity | None: ...
	
	@abstractmethod
	def save(self, ordre_recette: OrdreRecetteEntity) -> OrdreRecetteEntity: ...

	@abstractmethod
	def update(self, id: int, ordre_recette: OrdreRecetteEntity) -> OrdreRecetteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> OrdreRecetteEntity: ...


class IOrdreRecetteService(ABC):
	@abstractmethod
	def get_all(self,) -> List[OrdreRecetteEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[OrdreRecetteEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> OrdreRecetteEntity: ...

	@abstractmethod
	def save(self, validated: OrdreRecetteEntity) -> OrdreRecetteEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: OrdreRecetteEntity
	) -> OrdreRecetteEntity: ...

	@abstractmethod
	def delete(self, id: int) -> OrdreRecetteEntity: ...