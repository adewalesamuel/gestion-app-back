from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.demande import Demande
from .entity import DemandeEntity

class IDemandeFactory(ABC):
	@abstractmethod
	def entity_to_model(self, demande: DemandeEntity) -> Demande: ...
	
	@abstractmethod
	def model_to_entity(self, model: Demande) -> DemandeEntity: ...

	
class IDemandeValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DemandeEntity: ...


class IDemandeSerializer(ABC):
	@abstractmethod
	def serialize(self, demande: DemandeEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, demandes: List[DemandeEntity]
	) -> Any: ...

	
class IDemandeRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DemandeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[DemandeEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DemandeEntity | None: ...
	
	@abstractmethod
	def get_by_user_id(
		self, id: int, user_id: int
	) -> DemandeEntity | None: ...
	
	@abstractmethod
	def save(self, demande: DemandeEntity) -> DemandeEntity: ...

	@abstractmethod
	def update(self, id: int, demande: DemandeEntity) -> DemandeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeEntity: ...


class IDemandeService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DemandeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]: ...
		
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[DemandeEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DemandeEntity: ...
	
	@abstractmethod
	def find_by_user_id(
		self, id: int | None, user_id: int
	) -> DemandeEntity: ...

	@abstractmethod
	def save(self, validated: DemandeEntity) -> DemandeEntity: ...
	
	@abstractmethod
	def save_by_user_id(
		self, validated: DemandeEntity, user_id: int
	) -> DemandeEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DemandeEntity
	) -> DemandeEntity: ...
	 
	@abstractmethod
	def update_by_user_id(
		self, id: int, validated: DemandeEntity, user_id: int
	) -> DemandeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DemandeEntity: ...
	
	@abstractmethod
	def delete_by_user_id(
		self, id: int, user_id: int
	) -> DemandeEntity: ...