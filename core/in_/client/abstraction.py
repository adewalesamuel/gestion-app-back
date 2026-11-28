from abc import ABC, abstractmethod
from typing import Any, List

from ....models.in_.client import Client
from .entity import ClientEntity

class IClientFactory(ABC):
	@abstractmethod
	def entity_to_model(self, client: ClientEntity) -> Client: ...
	
	@abstractmethod
	def model_to_entity(self, model: Client) -> ClientEntity: ...

	
class IClientValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ClientEntity: ...


class IClientSerializer(ABC):
	@abstractmethod
	def serialize(self, client: ClientEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, clients: List[ClientEntity]
	) -> Any: ...

	
class IClientRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ClientEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClientEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ClientEntity | None: ...
	
	@abstractmethod
	def save(self, client: ClientEntity) -> ClientEntity: ...

	@abstractmethod
	def update(self, id: int, client: ClientEntity) -> ClientEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ClientEntity: ...


class IClientService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ClientEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClientEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ClientEntity: ...

	@abstractmethod
	def save(self, validated: ClientEntity) -> ClientEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ClientEntity
	) -> ClientEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ClientEntity: ...