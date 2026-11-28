from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.utilisateur import Utilisateur
from .entity import UtilisateurEntity

class IUtilisateurFactory(ABC):
	@abstractmethod
	def entity_to_model(self, utilisateur: UtilisateurEntity) -> Utilisateur: ...
	
	@abstractmethod
	def model_to_entity(self, model: Utilisateur) -> UtilisateurEntity: ...

	
class IUtilisateurValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> UtilisateurEntity: ...


class IUtilisateurSerializer(ABC):
	@abstractmethod
	def serialize(self, utilisateur: UtilisateurEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, utilisateurs: List[UtilisateurEntity]
	) -> Any: ...

	
class IUtilisateurRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[UtilisateurEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UtilisateurEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> UtilisateurEntity | None: ...
	
	@abstractmethod
	def save(self, utilisateur: UtilisateurEntity) -> UtilisateurEntity: ...

	@abstractmethod
	def update(self, id: int, utilisateur: UtilisateurEntity) -> UtilisateurEntity: ...

	@abstractmethod
	def delete(self, id: int) -> UtilisateurEntity: ...


class IUtilisateurService(ABC):
	@abstractmethod
	def get_all(self,) -> List[UtilisateurEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UtilisateurEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> UtilisateurEntity: ...

	@abstractmethod
	def save(self, validated: UtilisateurEntity) -> UtilisateurEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: UtilisateurEntity
	) -> UtilisateurEntity: ...

	@abstractmethod
	def delete(self, id: int) -> UtilisateurEntity: ...