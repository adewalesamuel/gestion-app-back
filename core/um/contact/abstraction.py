from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.contact import UM_Contact
from .entity import ContactEntity

class IContactFactory(ABC):
	@abstractmethod
	def entity_to_model(self, contact: ContactEntity) -> UM_Contact: ...
	
	@abstractmethod
	def model_to_entity(self, model: UM_Contact) -> ContactEntity: ...

	
class IContactValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ContactEntity: ...


class IContactSerializer(ABC):
	@abstractmethod
	def serialize(self, contact: ContactEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, contacts: List[ContactEntity]
	) -> Any: ...

	
class IContactRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ContactEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ContactEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ContactEntity | None: ...
	
	@abstractmethod
	def save(self, contact: ContactEntity) -> ContactEntity: ...

	@abstractmethod
	def update(self, id: int, contact: ContactEntity) -> ContactEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ContactEntity: ...


class IContactService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ContactEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ContactEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ContactEntity: ...

	@abstractmethod
	def save(self, validated: ContactEntity) -> ContactEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ContactEntity
	) -> ContactEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ContactEntity: ...