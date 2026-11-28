from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.payment_type import PaymentType
from .entity import PaymentTypeEntity

class IPaymentTypeFactory(ABC):
	@abstractmethod
	def entity_to_model(self, payment_type: PaymentTypeEntity) -> PaymentType: ...
	
	@abstractmethod
	def model_to_entity(self, model: PaymentType) -> PaymentTypeEntity: ...

	
class IPaymentTypeValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PaymentTypeEntity: ...


class IPaymentTypeSerializer(ABC):
	@abstractmethod
	def serialize(self, payment_type: PaymentTypeEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, payment_types: List[PaymentTypeEntity]
	) -> Any: ...

	
class IPaymentTypeRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PaymentTypeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PaymentTypeEntity | None: ...
	
	@abstractmethod
	def save(self, payment_type: PaymentTypeEntity) -> PaymentTypeEntity: ...

	@abstractmethod
	def update(self, id: int, payment_type: PaymentTypeEntity) -> PaymentTypeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentTypeEntity: ...


class IPaymentTypeService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PaymentTypeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PaymentTypeEntity: ...

	@abstractmethod
	def save(self, validated: PaymentTypeEntity) -> PaymentTypeEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PaymentTypeEntity
	) -> PaymentTypeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentTypeEntity: ...