from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.bank import Bank
from .entity import BankEntity

class IBankFactory(ABC):
	@abstractmethod
	def entity_to_model(self, bank: BankEntity) -> Bank: ...
	
	@abstractmethod
	def model_to_entity(self, model: Bank) -> BankEntity: ...

	
class IBankValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> BankEntity: ...


class IBankSerializer(ABC):
	@abstractmethod
	def serialize(self, bank: BankEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, banks: List[BankEntity]
	) -> Any: ...

	
class IBankRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[BankEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[BankEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> BankEntity | None: ...
	
	@abstractmethod
	def save(self, bank: BankEntity) -> BankEntity: ...

	@abstractmethod
	def update(self, id: int, bank: BankEntity) -> BankEntity: ...

	@abstractmethod
	def delete(self, id: int) -> BankEntity: ...


class IBankService(ABC):
	@abstractmethod
	def get_all(self,) -> List[BankEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[BankEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> BankEntity: ...

	@abstractmethod
	def save(self, validated: BankEntity) -> BankEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: BankEntity
	) -> BankEntity: ...

	@abstractmethod
	def delete(self, id: int) -> BankEntity: ...