from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.investissement import Investissement
from .entity import InvestissementEntity

class IInvestissementFactory(ABC):
	@abstractmethod
	def entity_to_model(self, investissement: InvestissementEntity) -> Investissement: ...
	
	@abstractmethod
	def model_to_entity(self, model: Investissement) -> InvestissementEntity: ...

	
class IInvestissementValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> InvestissementEntity: ...


class IInvestissementSerializer(ABC):
	@abstractmethod
	def serialize(self, investissement: InvestissementEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, investissements: List[InvestissementEntity]
	) -> Any: ...

	
class IInvestissementRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[InvestissementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InvestissementEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> InvestissementEntity | None: ...
	
	@abstractmethod
	def save(self, investissement: InvestissementEntity) -> InvestissementEntity: ...

	@abstractmethod
	def update(self, id: int, investissement: InvestissementEntity) -> InvestissementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> InvestissementEntity: ...


class IInvestissementService(ABC):
	@abstractmethod
	def get_all(self,) -> List[InvestissementEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InvestissementEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> InvestissementEntity: ...

	@abstractmethod
	def save(self, validated: InvestissementEntity) -> InvestissementEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: InvestissementEntity
	) -> InvestissementEntity: ...

	@abstractmethod
	def delete(self, id: int) -> InvestissementEntity: ...