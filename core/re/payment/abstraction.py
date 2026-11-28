from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.payment import Payment
from .entity import PaymentEntity

class IPaymentFactory(ABC):
	@abstractmethod
	def entity_to_model(self, payment: PaymentEntity) -> Payment: ...
	
	@abstractmethod
	def model_to_entity(self, model: Payment) -> PaymentEntity: ...

	
class IPaymentValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PaymentEntity: ...


class IPaymentSerializer(ABC):
	@abstractmethod
	def serialize(self, payment: PaymentEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, payments: List[PaymentEntity]
	) -> Any: ...

	
class IPaymentRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PaymentEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PaymentEntity | None: ...
	
	@abstractmethod
	def save(self, payment: PaymentEntity) -> PaymentEntity: ...

	@abstractmethod
	def update(self, id: int, payment: PaymentEntity) -> PaymentEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentEntity: ...


class IPaymentService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PaymentEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PaymentEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PaymentEntity: ...

	@abstractmethod
	def save(self, validated: PaymentEntity) -> PaymentEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PaymentEntity
	) -> PaymentEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PaymentEntity: ...