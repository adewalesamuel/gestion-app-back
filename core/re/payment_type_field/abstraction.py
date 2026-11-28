from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.payment_type_field import PaymentTypeField
from .entity import PaymentTypeFieldEntity

class IPaymentTypeFieldFactory(ABC):
	@abstractmethod
	def entity_to_model(self, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeField: ...
	
	@abstractmethod
	def model_to_entity(self, model: PaymentTypeField) -> PaymentTypeFieldEntity: ...

	
class IPaymentTypeFieldValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PaymentTypeFieldEntity: ...


class IPaymentTypeFieldSerializer(ABC):
	@abstractmethod
	def serialize(self, payment_type_field: PaymentTypeFieldEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, payment_type_fields: List[PaymentTypeFieldEntity]
	) -> Any: ...

	
class IPaymentTypeFieldRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PaymentTypeFieldEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeFieldEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PaymentTypeFieldEntity | None: ...
	
	@abstractmethod
	def save(self, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeFieldEntity: ...

	@abstractmethod
	def update(self, id: int, payment_type_field: PaymentTypeFieldEntity) -> PaymentTypeFieldEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentTypeFieldEntity: ...


class IPaymentTypeFieldService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PaymentTypeFieldEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentTypeFieldEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PaymentTypeFieldEntity: ...

	@abstractmethod
	def save(self, validated: PaymentTypeFieldEntity) -> PaymentTypeFieldEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PaymentTypeFieldEntity
	) -> PaymentTypeFieldEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentTypeFieldEntity: ...